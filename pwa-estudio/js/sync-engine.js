(function (root, factory) {
  'use strict';
  const api = factory();
  root.SyncEngine = api;
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  const GIST_FILENAME = 'genai_leader_neuro_state.json';
  const GIST_API_BASE = 'https://api.github.com/gists/';
  const STORAGE_KEY_STATE = 'genai_leader_neuro_state_v2';
  const STORAGE_KEY_CONFIG = 'genai_leader_sync_config_v1';
  const STORAGE_KEY_PENDING = 'genai_leader_sync_pending_v1';
  const MAX_SESSIONS = 50;
  const DEFAULT_DEBOUNCE_MS = 2500;

  let debounceTimer = null;
  let debounceCancel = null;
  let onlineListenerBound = false;

  const memoryFallbackStore = new Map();
  const memoryStorage = {
    getItem(key) {
      return memoryFallbackStore.has(key) ? memoryFallbackStore.get(key) : null;
    },
    setItem(key, val) {
      memoryFallbackStore.set(key, String(val));
    },
    removeItem(key) {
      memoryFallbackStore.delete(key);
    }
  };

  function resolveStorage(storage) {
    if (storage && typeof storage.getItem === 'function' && typeof storage.setItem === 'function') {
      return storage;
    }
    try {
      if (typeof globalThis !== 'undefined' && globalThis.localStorage) {
        return globalThis.localStorage;
      }
    } catch (_) {
      // Ignore restricted storage access
    }
    return memoryStorage;
  }

  function createEmptyState() {
    return {
      version: 2,
      progress: {},
      checklist: {},
      sessions: [],
      updatedAt: 0
    };
  }

  function normalizeState(raw) {
    const empty = createEmptyState();
    if (!raw || typeof raw !== 'object') return empty;
    return {
      version: 2,
      progress: raw.progress && typeof raw.progress === 'object' && !Array.isArray(raw.progress) ? { ...raw.progress } : {},
      checklist: raw.checklist && typeof raw.checklist === 'object' && !Array.isArray(raw.checklist) ? { ...raw.checklist } : {},
      sessions: Array.isArray(raw.sessions) ? raw.sessions.slice() : [],
      updatedAt: typeof raw.updatedAt === 'number' && Number.isFinite(raw.updatedAt) ? raw.updatedAt : 0
    };
  }

  function normalizeChecklistItem(val, fallbackTs) {
    if (typeof val === 'boolean') {
      return { done: val, updatedAt: fallbackTs || 0 };
    }
    if (val && typeof val === 'object') {
      return {
        done: Boolean(val.done),
        updatedAt: typeof val.updatedAt === 'number' && Number.isFinite(val.updatedAt) ? val.updatedAt : (fallbackTs || 0)
      };
    }
    return null;
  }

  /**
   * Fusión determinista iPhone <-> Mac sin pérdida de datos.
   */
  function mergeStates(localState, remoteState) {
    const local = normalizeState(localState);
    const remote = normalizeState(remoteState);

    const progress = {};
    const allQIds = new Set([...Object.keys(remote.progress), ...Object.keys(local.progress)]);
    let maxUpdatedAt = Math.max(local.updatedAt || 0, remote.updatedAt || 0);

    for (const qId of allQIds) {
      const lRec = local.progress[qId];
      const rRec = remote.progress[qId];
      let winner = null;
      if (lRec && !rRec) {
        winner = { ...lRec };
      } else if (!lRec && rRec) {
        winner = { ...rRec };
      } else if (lRec && rRec) {
        const lTs = typeof lRec.updatedAt === 'number' ? lRec.updatedAt : 0;
        const rTs = typeof rRec.updatedAt === 'number' ? rRec.updatedAt : 0;
        if (lTs > rTs) {
          winner = { ...lRec };
        } else if (rTs > lTs) {
          winner = { ...rRec };
        } else {
          winner = (lRec.attempts || 0) >= (rRec.attempts || 0) ? { ...lRec } : { ...rRec };
        }
      }
      if (winner) {
        progress[qId] = winner;
        if (typeof winner.updatedAt === 'number' && winner.updatedAt > maxUpdatedAt) {
          maxUpdatedAt = winner.updatedAt;
        }
      }
    }

    const checklist = {};
    const allKeys = new Set([...Object.keys(remote.checklist), ...Object.keys(local.checklist)]);
    for (const key of allKeys) {
      const lItem = normalizeChecklistItem(local.checklist[key], local.updatedAt);
      const rItem = normalizeChecklistItem(remote.checklist[key], remote.updatedAt);
      let winner = null;
      if (lItem && !rItem) {
        winner = lItem;
      } else if (!lItem && rItem) {
        winner = rItem;
      } else if (lItem && rItem) {
        winner = lItem.updatedAt >= rItem.updatedAt ? lItem : rItem;
      }
      if (winner) {
        checklist[key] = winner;
        if (winner.updatedAt > maxUpdatedAt) {
          maxUpdatedAt = winner.updatedAt;
        }
      }
    }

    const sessionMap = new Map();
    const ingestSession = (sess) => {
      if (!sess || typeof sess !== 'object') return;
      const sid = sess.id || sess.sessionId;
      if (!sid) return;
      const normalized = { ...sess, id: sid };
      const existing = sessionMap.get(sid);
      if (!existing) {
        sessionMap.set(sid, normalized);
      } else {
        const prevTs = existing.completedAt || existing.updatedAt || 0;
        const nextTs = normalized.completedAt || normalized.updatedAt || 0;
        if (nextTs >= prevTs) {
          sessionMap.set(sid, normalized);
        }
      }
    };

    remote.sessions.forEach(ingestSession);
    local.sessions.forEach(ingestSession);

    const sessions = Array.from(sessionMap.values())
      .sort((a, b) => {
        const ta = a.completedAt || a.createdAt || a.updatedAt || 0;
        const tb = b.completedAt || b.createdAt || b.updatedAt || 0;
        if (ta !== tb) return ta - tb;
        return String(a.id).localeCompare(String(b.id));
      })
      .slice(-MAX_SESSIONS);

    return {
      version: 2,
      progress,
      checklist,
      sessions,
      updatedAt: maxUpdatedAt
    };
  }

  function utf8ToBase64(str) {
    const encoder = new TextEncoder();
    const bytes = encoder.encode(str);
    if (typeof Buffer !== 'undefined') {
      return Buffer.from(bytes).toString('base64');
    }
    let binary = '';
    const chunkSize = 0x8000;
    for (let i = 0; i < bytes.length; i += chunkSize) {
      binary += String.fromCharCode.apply(null, bytes.subarray(i, i + chunkSize));
    }
    return btoa(binary);
  }

  function base64ToUtf8(b64) {
    const clean = String(b64).replace(/\s+/g, '');
    let std = clean.replace(/-/g, '+').replace(/_/g, '/');
    while (std.length % 4 !== 0) {
      std += '=';
    }
    if (!/^[A-Za-z0-9+/]*={0,2}$/.test(std) || std.length === 0) {
      throw new Error('Invalid base64 string');
    }
    let bytes;
    if (typeof Buffer !== 'undefined') {
      bytes = new Uint8Array(Buffer.from(std, 'base64'));
    } else {
      const binary = atob(std);
      bytes = new Uint8Array(binary.length);
      for (let i = 0; i < binary.length; i++) {
        bytes[i] = binary.charCodeAt(i);
      }
    }
    const decoder = new TextDecoder('utf-8', { fatal: true });
    return decoder.decode(bytes);
  }

  function toBase64Url(stdBase64) {
    return stdBase64.replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/g, '');
  }

  function encodeSyncPayload(config) {
    if (!config || typeof config !== 'object') {
      throw new Error('Sync config must be an object');
    }
    const gistId = String(config.gistId || '').trim();
    const token = String(config.token || '').trim();
    if (!gistId || !token) {
      throw new Error('Both gistId and token are required');
    }
    return toBase64Url(utf8ToBase64(JSON.stringify({ gistId, token })));
  }

  function parseSyncHash(hashString) {
    if (typeof hashString !== 'string' || !hashString.trim()) {
      return null;
    }
    try {
      const trimmed = hashString.trim();
      let payload = null;
      const hashSyncIdx = trimmed.indexOf('#sync=');
      if (hashSyncIdx !== -1) {
        payload = trimmed.slice(hashSyncIdx + 6);
      } else if (trimmed.startsWith('sync=')) {
        payload = trimmed.slice(5);
      } else if (trimmed.startsWith('#')) {
        return null;
      } else {
        payload = trimmed;
      }

      const ampIdx = payload.indexOf('&');
      if (ampIdx !== -1) payload = payload.slice(0, ampIdx);
      if (!payload) return null;

      const jsonStr = base64ToUtf8(payload);
      const parsed = JSON.parse(jsonStr);
      if (
        !parsed ||
        typeof parsed !== 'object' ||
        typeof parsed.gistId !== 'string' ||
        typeof parsed.token !== 'string'
      ) {
        return null;
      }
      const gistId = parsed.gistId.trim();
      const token = parsed.token.trim();
      if (!gistId || !token) return null;
      return { gistId, token };
    } catch (_) {
      return null;
    }
  }

  function exportBackupCode(state) {
    const normalized = normalizeState(state);
    return toBase64Url(utf8ToBase64(JSON.stringify(normalized)));
  }

  function importBackupCode(codeString) {
    if (typeof codeString !== 'string' || !codeString.trim()) {
      return null;
    }
    try {
      const cleaned = codeString.trim();
      const jsonStr = base64ToUtf8(cleaned);
      const parsed = JSON.parse(jsonStr);
      if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) {
        return null;
      }
      if (typeof parsed.progress !== 'object' && typeof parsed.version !== 'number') {
        return null;
      }
      return normalizeState(parsed);
    } catch (_) {
      return null;
    }
  }

  function loadLocalState(storage) {
    const st = resolveStorage(storage);
    try {
      const raw = st.getItem(STORAGE_KEY_STATE);
      if (!raw) return createEmptyState();
      return normalizeState(JSON.parse(raw));
    } catch (_) {
      return createEmptyState();
    }
  }

  function saveLocalState(state, storage) {
    const st = resolveStorage(storage);
    const normalized = normalizeState(state);
    st.setItem(STORAGE_KEY_STATE, JSON.stringify(normalized));
    return normalized;
  }

  function configureGistSync(config, storage) {
    const st = resolveStorage(storage);
    if (!config || !config.gistId || !config.token) {
      return null;
    }
    const clean = {
      gistId: String(config.gistId).trim(),
      token: String(config.token).trim()
    };
    st.setItem(STORAGE_KEY_CONFIG, JSON.stringify(clean));
    return clean;
  }

  function getSyncConfig(storage) {
    const st = resolveStorage(storage);
    try {
      const raw = st.getItem(STORAGE_KEY_CONFIG);
      if (!raw) return null;
      const parsed = JSON.parse(raw);
      if (!parsed || !parsed.gistId || !parsed.token) return null;
      return { gistId: String(parsed.gistId), token: String(parsed.token) };
    } catch (_) {
      return null;
    }
  }

  function clearSyncConfig(storage) {
    const st = resolveStorage(storage);
    st.removeItem(STORAGE_KEY_CONFIG);
  }

  function getPendingSync(storage) {
    const st = resolveStorage(storage);
    return st.getItem(STORAGE_KEY_PENDING) === 'true';
  }

  function setPendingSync(flag, storage) {
    const st = resolveStorage(storage);
    if (flag) {
      st.setItem(STORAGE_KEY_PENDING, 'true');
    } else {
      st.removeItem(STORAGE_KEY_PENDING);
    }
  }

  function resolveFetch(fetchImpl) {
    if (typeof fetchImpl === 'function') return fetchImpl;
    if (typeof globalThis !== 'undefined' && typeof globalThis.fetch === 'function') {
      return globalThis.fetch.bind(globalThis);
    }
    return null;
  }

  async function pullFromGist(config, fetchImpl) {
    const doFetch = resolveFetch(fetchImpl);
    if (!doFetch) throw new Error('fetch is not available');
    if (!config || !config.gistId || !config.token) {
      throw new Error('Missing gistId or token');
    }

    const res = await doFetch(`${GIST_API_BASE}${encodeURIComponent(config.gistId)}`, {
      method: 'GET',
      headers: {
        Accept: 'application/vnd.github+json',
        Authorization: `Bearer ${config.token}`
      }
    });

    if (!res.ok) {
      throw new Error(`Gist GET failed with status ${res.status}`);
    }

    const data = await res.json();
    const fileEntry = data && data.files ? data.files[GIST_FILENAME] : null;
    if (!fileEntry || !fileEntry.content) {
      return { state: createEmptyState(), missingRemoteFile: true };
    }

    try {
      const parsed = JSON.parse(fileEntry.content);
      return { state: normalizeState(parsed), missingRemoteFile: false };
    } catch (_) {
      return { state: createEmptyState(), missingRemoteFile: true };
    }
  }

  async function pushToGist(state, config, fetchImpl) {
    const doFetch = resolveFetch(fetchImpl);
    if (!doFetch) throw new Error('fetch is not available');
    if (!config || !config.gistId || !config.token) {
      throw new Error('Missing gistId or token');
    }

    const normalized = normalizeState(state);
    const res = await doFetch(`${GIST_API_BASE}${encodeURIComponent(config.gistId)}`, {
      method: 'PATCH',
      headers: {
        Accept: 'application/vnd.github+json',
        'Content-Type': 'application/json',
        Authorization: `Bearer ${config.token}`
      },
      body: JSON.stringify({
        files: {
          [GIST_FILENAME]: {
            content: JSON.stringify(normalized)
          }
        }
      })
    });

    if (!res.ok) {
      throw new Error(`Gist PATCH failed with status ${res.status}`);
    }

    return normalized;
  }

  function isNavigatorOffline() {
    return typeof navigator !== 'undefined' && navigator.onLine === false;
  }

  async function syncNow(opts) {
    const options = opts && typeof opts === 'object' ? opts : {};
    const st = resolveStorage(options.storage);
    const config = options.config || getSyncConfig(st);
    const localState = options.localState ? normalizeState(options.localState) : loadLocalState(st);

    if (!config || !config.gistId || !config.token) {
      return { ok: false, reason: 'not_configured', pendingSync: false, state: localState };
    }

    if (isNavigatorOffline()) {
      setPendingSync(true, st);
      return { ok: false, reason: 'offline', pendingSync: true, state: localState };
    }

    try {
      const { state: remoteState, missingRemoteFile } = await pullFromGist(config, options.fetchImpl);
      const merged = mergeStates(localState, remoteState);
      saveLocalState(merged, st);

      const remoteSnapshot = JSON.stringify(remoteState);
      const mergedSnapshot = JSON.stringify(merged);
      const needsPush = missingRemoteFile || remoteSnapshot !== mergedSnapshot;

      if (needsPush) {
        await pushToGist(merged, config, options.fetchImpl);
      }

      setPendingSync(false, st);
      return { ok: true, state: merged, pushed: needsPush, pendingSync: false };
    } catch (err) {
      setPendingSync(true, st);
      return {
        ok: false,
        reason: 'network_error',
        error: err && err.message ? err.message : String(err),
        pendingSync: true,
        state: localState
      };
    }
  }

  function scheduleAutoSync(opts) {
    const options = opts && typeof opts === 'object' ? opts : {};
    const delayMs = typeof options.delayMs === 'number' && options.delayMs >= 0 ? options.delayMs : DEFAULT_DEBOUNCE_MS;
    if (debounceTimer !== null) {
      clearTimeout(debounceTimer);
      debounceTimer = null;
    }
    if (debounceCancel) {
      debounceCancel({ ok: false, reason: 'debounced' });
      debounceCancel = null;
    }
    return new Promise((resolve) => {
      debounceCancel = resolve;
      debounceTimer = setTimeout(async () => {
        debounceTimer = null;
        debounceCancel = null;
        const result = await syncNow(options);
        resolve(result);
      }, delayMs);
    });
  }

  function initOnlineRetry(opts) {
    if (onlineListenerBound) return;
    if (typeof window !== 'undefined' && typeof window.addEventListener === 'function') {
      onlineListenerBound = true;
      window.addEventListener('online', () => {
        if (getPendingSync()) {
          syncNow(opts);
        }
      });
    }
  }

  initOnlineRetry();

  return {
    GIST_FILENAME,
    STORAGE_KEY_STATE,
    STORAGE_KEY_CONFIG,
    STORAGE_KEY_PENDING,
    createEmptyState,
    mergeStates,
    encodeSyncPayload,
    parseSyncHash,
    exportBackupCode,
    importBackupCode,
    loadLocalState,
    saveLocalState,
    configureGistSync,
    getSyncConfig,
    clearSyncConfig,
    getPendingSync,
    setPendingSync,
    pullFromGist,
    pushToGist,
    syncNow,
    scheduleAutoSync,
    initOnlineRetry
  };
});

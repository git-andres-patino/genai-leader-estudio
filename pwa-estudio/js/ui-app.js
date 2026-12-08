(function () {
  'use strict';

  const SECTION_LABELS = {
    S1: 'Sección 1: Aspectos básicos de la IA generativa (30%)',
    S2: 'Sección 2: Oferta de IA generativa de Google Cloud (35%)',
    S3: 'Sección 3: Técnicas para mejorar resultados de modelos (20%)',
    S4: 'Sección 4: Estrategias comerciales para soluciones de IA (15%)'
  };

  const SOURCE_LABELS = {
    sample: 'Oficial Sample',
    slides: 'Diapositivas',
    skills: 'Skills Boost',
    mentor: 'Mentoría'
  };

  const STATUS_META = {
    blindspot: { label: '🔴 Punto Ciego', cls: 'pill-red' },
    gap: { label: '🟠 Fallada', cls: 'pill-amber' },
    lucky: { label: '🟡 Con duda', cls: 'pill-amber' },
    mastered: { label: '🟢 Dominada', cls: 'pill-emerald' },
    unanswered: { label: '⚪ Nueva', cls: 'pill' }
  };

  const LEVEL_META = {
    meets: { label: '🟢 Dominado ≥85%', pillCls: 'pill-emerald', fillCls: 'fill-meets' },
    borderline: { label: '🟡 Al límite 70–84%', pillCls: 'pill-amber', fillCls: 'fill-borderline' },
    risk: { label: '🔴 Reforzar <70%', pillCls: 'pill-red', fillCls: 'fill-risk' },
    untested: { label: '⚪ Sin evaluar', pillCls: 'pill', fillCls: 'fill-untested' }
  };

  const app = {
    questions: [],
    questionsById: new Map(),
    library: null,
    topicsById: new Map(),
    state: null,
    activeTab: 'home',
    pretestEnabled: true,
    blindMode: false,
    libSectionFilter: 'ALL',
    libSearch: '',
    matrixSearch: '',
    bankFilters: {
      search: '',
      section: 'ALL',
      subtopic: 'ALL',
      source: 'ALL',
      status: 'ALL',
      limit: 30
    },
    session: null,
    examTimerHandle: null,
    nihTimerHandle: null,
    toastTimerHandle: null
  };

  function $(id) {
    return document.getElementById(id);
  }

  function escapeHtml(val) {
    return String(val == null ? '' : val)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function showToast(msg) {
    const el = $('toast-banner');
    if (!el) return;
    el.textContent = msg;
    el.classList.remove('hidden');
    if (app.toastTimerHandle) clearTimeout(app.toastTimerHandle);
    app.toastTimerHandle = setTimeout(() => {
      el.classList.add('hidden');
    }, 3200);
  }

  function initTheme() {
    const saved = localStorage.getItem('genai_leader_theme') || 'light';
    applyTheme(saved);
    const btn = $('theme-toggle-btn');
    if (btn) {
      btn.addEventListener('click', () => {
        const next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
        applyTheme(next);
      });
    }
  }

  function applyTheme(theme) {
    if (theme === 'dark') {
      document.documentElement.setAttribute('data-theme', 'dark');
    } else {
      document.documentElement.removeAttribute('data-theme');
    }
    localStorage.setItem('genai_leader_theme', theme);
    const btn = $('theme-toggle-btn');
    if (btn) btn.textContent = theme === 'dark' ? '☀️' : '🌙';
  }

  function updateCountdown() {
    const el = $('exam-countdown-text');
    if (!el) return;
    const targetIso = app.library && app.library.examMeta && app.library.examMeta.date_iso
      ? app.library.examMeta.date_iso
      : '2027-01-19T08:45:00-05:00';
    const targetMs = Date.parse(targetIso);
    const diffMs = targetMs - Date.now();
    if (!Number.isFinite(diffMs) || diffMs <= 0) {
      el.textContent = '¡Es día del examen! Confía en tu criterio.';
      return;
    }
    const totalHours = Math.floor(diffMs / 3600000);
    const days = Math.floor(totalHours / 24);
    const hours = totalHours % 24;
    el.textContent = `Faltan ${days} días y ${hours} h`;
  }

  function updateSyncIndicators(customMessage) {
    const cfg = window.SyncEngine.getSyncConfig();
    const pending = window.SyncEngine.getPendingSync();
    const headerPill = $('header-sync-pill');
    const heroBadge = $('hero-sync-badge');
    const panelBadge = $('sync-panel-badge');
    const detail = $('sync-status-detail');
    const disconnectBtn = $('sync-disconnect-btn');

    let label = '📱 Local';
    let cls = 'pill';
    let desc = 'Aún no conectado a GitHub Gist. Estudia offline y conecta cuando quieras sincronizar iPhone ↔ Mac.';

    if (cfg && cfg.gistId) {
      if (pending) {
        label = '⏳ Pendiente';
        cls = 'pill pill-amber';
        desc = `Conectado al Gist ${cfg.gistId.slice(0, 8)}… con cambios pendientes por subir cuando haya red.`;
      } else {
        label = '☁️ Sincronizado';
        cls = 'pill pill-emerald';
        desc = `Conectado al Gist ${cfg.gistId.slice(0, 8)}… (fusión automática iPhone ↔ Mac activa).`;
      }
      if (disconnectBtn) disconnectBtn.classList.remove('hidden');
    } else if (disconnectBtn) {
      disconnectBtn.classList.add('hidden');
    }

    if (headerPill) {
      headerPill.textContent = label;
      headerPill.className = cls;
    }
    if (heroBadge) heroBadge.textContent = label;
    if (panelBadge) {
      panelBadge.textContent = label;
      panelBadge.className = cls;
    }
    if (detail) {
      detail.textContent = customMessage || desc;
    }
  }

  function persistStateAndSync() {
    app.state.updatedAt = Date.now();
    window.SyncEngine.saveLocalState(app.state);
    updateSyncIndicators();
    window.SyncEngine.scheduleAutoSync({ localState: app.state }).then((res) => {
      if (res && res.ok && res.state) {
        app.state = res.state;
      }
      updateSyncIndicators();
    });
  }

  function switchTab(tabName) {
    app.activeTab = tabName;
    const views = ['home', 'library', 'matrix', 'bank', 'plan'];
    views.forEach((v) => {
      const sec = $(`view-${v}`);
      if (sec) sec.classList.toggle('hidden', v !== tabName);
    });
    document.querySelectorAll('[data-tab]').forEach((btn) => {
      btn.classList.toggle('active', btn.getAttribute('data-tab') === tabName);
    });
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  function renderHome() {
    const radar = window.NeuroEngine.computeRadar(app.questions, app.state.progress, Date.now());
    const readinessEl = $('header-readiness-pill');
    if (readinessEl) readinessEl.textContent = `${radar.readinessScore}% Listo`;

    const blindPill = $('blindspot-counter-pill');
    if (blindPill) blindPill.textContent = `🔴 ${radar.overall.blindspots} Puntos Ciegos`;

    const duePill = $('due-today-pill');
    if (duePill) duePill.textContent = `⏰ ${radar.overall.dueToday} por repasar hoy`;

    const heroGrid = $('hero-stats-grid');
    if (heroGrid) {
      heroGrid.innerHTML = `
        <div class="hero-stat-box">
          <div class="hero-stat-val">${radar.readinessScore}%</div>
          <div class="hero-stat-lbl">Preparación ponderada</div>
        </div>
        <div class="hero-stat-box">
          <div class="hero-stat-val">${radar.overall.mastered}/${radar.overall.total}</div>
          <div class="hero-stat-lbl">Dominio real (seguro)</div>
        </div>
        <div class="hero-stat-box">
          <div class="hero-stat-val">${radar.overall.blindspots}</div>
          <div class="hero-stat-lbl">🔴 Puntos ciegos</div>
        </div>
        <div class="hero-stat-box">
          <div class="hero-stat-val">${radar.overall.dueToday}</div>
          <div class="hero-stat-lbl">⏰ Repasos hoy</div>
        </div>
      `;
    }

    const secList = $('radar-sections-list');
    if (secList) {
      secList.innerHTML = window.NeuroEngine.SECTION_ORDER.map((secId) => {
        const sec = radar.sections[secId];
        const lm = LEVEL_META[sec.level] || LEVEL_META.untested;
        const barPct = Math.min(100, Math.max(0, sec.answered > 0 ? sec.answeredMasteryPct : 0));
        return `
          <div class="radar-item">
            <div class="radar-head">
              <span class="radar-title">${escapeHtml(SECTION_LABELS[secId])}</span>
              <span class="pill ${lm.pillCls}">${lm.label}</span>
            </div>
            <div class="progress-track">
              <div class="progress-fill ${lm.fillCls}" style="width: ${barPct}%;"></div>
            </div>
            <div class="radar-meta">
              <span>Dominio respondidas: <strong>${sec.answeredMasteryPct}%</strong> • Cobertura: ${sec.answered}/${sec.total}</span>
              <span>🟢 ${sec.mastered} • 🟡 ${sec.lucky} • 🟠 ${sec.gaps} • 🔴 ${sec.blindspots}</span>
            </div>
          </div>
        `;
      }).join('');
    }

    const weakGrid = $('weak-subtopics-grid');
    if (weakGrid) {
      weakGrid.innerHTML = radar.topWeakSubtopics.map((sub) => {
        const topic = app.topicsById.get(sub.subtopicId);
        const title = topic ? topic.title : `Subtema ${sub.subtopicId}`;
        const acc = sub.answered > 0 ? Math.round((sub.mastered / sub.answered) * 100) : 0;
        const badgeHtml = sub.blindspots > 0
          ? `<span class="pill pill-red">🔴 ${sub.blindspots} Punto(s) Ciego(s)</span>`
          : sub.gaps > 0
            ? `<span class="pill pill-amber">🟠 ${sub.gaps} Brecha(s)</span>`
            : `<span class="pill">⚪ ${sub.answered}/${sub.total} vistas</span>`;
        return `
          <div class="weak-card">
            <div>
              <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; margin-bottom:6px;">
                <strong>Subtema ${escapeHtml(sub.subtopicId)}</strong>
                ${badgeHtml}
              </div>
              <div style="font-size:13.5px; font-weight:600; margin-bottom:4px;">${escapeHtml(title)}</div>
              <div class="muted" style="font-size:12px;">
                Dominio: ${sub.answered > 0 ? acc + '%' : 'Sin evaluar'} • ${sub.mastered}/${sub.total} dominadas
              </div>
            </div>
            <div class="weak-actions">
              <button type="button" class="btn btn-outline btn-sm" data-open-sheet="${escapeHtml(sub.subtopicId)}" data-skip-pretest="0">📖 Entender a fondo</button>
              <button type="button" class="btn btn-primary btn-sm" data-train-subtopic="${escapeHtml(sub.subtopicId)}">🎯 Entrenar subtema</button>
            </div>
          </div>
        `;
      }).join('');
    }
  }

  function stopExamTimer() {
    if (app.examTimerHandle) {
      clearInterval(app.examTimerHandle);
      app.examTimerHandle = null;
    }
  }

  function formatMMSS(sec) {
    const s = Math.max(0, Math.floor(sec));
    const m = Math.floor(s / 60);
    const rem = s % 60;
    return `${String(m).padStart(2, '0')}:${String(rem).padStart(2, '0')}`;
  }

  function getSessionTitle(mode, opts) {
    const map = {
      diagnostic: '🧭 Diagnóstico Inicial (20 preg.)',
      weaknesses: '🩺 Entrenar Puntos Débiles',
      confusion: opts && opts.pairId ? '⚔️ Duelo de Par Confuso' : '⚔️ Duelo de Pares Confusos',
      daily: '⚡ Sprint Espaciado de Hoy',
      sample25: '🏆 25 Sample Questions Oficiales',
      exam55: '⏱️ Simulacro Real Cronometrado (55 preg.)',
      subtopic: opts && opts.subtopicId ? `🎯 Entrenamiento Subtema ${opts.subtopicId}` : '🎯 Entrenamiento por Subtema',
      single: '📝 Práctica Individual'
    };
    return map[mode] || '🚀 Sesión de Estudio';
  }

  function startStudySession(mode, opts) {
    stopExamTimer();
    let sessionQs;
    if (mode === 'single' && opts && opts.question) {
      sessionQs = [opts.question];
    } else {
      const count = mode === 'diagnostic' ? 20 : mode === 'exam55' ? 55 : 10;
      sessionQs = window.NeuroEngine.buildStudySession(mode, app.questions, app.state.progress, {
        count,
        subtopicId: opts && opts.subtopicId,
        pairId: opts && opts.pairId
      });
    }

    if (!sessionQs || sessionQs.length === 0) {
      showToast('No hay preguntas disponibles para ese filtro.');
      return;
    }

    app.session = {
      mode,
      title: getSessionTitle(mode, opts),
      questions: sessionQs,
      index: 0,
      shuffledOptions: window.NeuroEngine.shuffleQuestionOptions(sessionQs[0]),
      selectedIndices: new Set(),
      confidence: 'sure',
      graded: null,
      results: [],
      timerSeconds: mode === 'exam55' ? 105 * 60 : null,
      finished: false
    };

    if (mode === 'exam55') {
      app.examTimerHandle = setInterval(() => {
        if (!app.session || app.session.finished) {
          stopExamTimer();
          return;
        }
        app.session.timerSeconds -= 1;
        const clock = $('exam-timer-clock');
        if (clock) {
          clock.textContent = formatMMSS(app.session.timerSeconds);
          clock.classList.toggle('urgent', app.session.timerSeconds <= 600);
        }
        if (app.session.timerSeconds <= 0) {
          finishSession();
        }
      }, 1000);
    }

    switchTab('home');
    renderSessionArena();
  }

  function finishSession() {
    if (!app.session || app.session.finished) return;
    stopExamTimer();
    app.session.finished = true;

    const total = app.session.results.length;
    const correct = app.session.results.filter((r) => r.isCorrect).length;
    const blindspots = app.session.results.filter((r) => r.status === 'blindspot').length;

    app.state.sessions.push({
      mode: app.session.mode,
      title: app.session.title,
      total,
      correct,
      blindspots,
      finishedAt: Date.now()
    });
    if (app.state.sessions.length > 50) {
      app.state.sessions = app.state.sessions.slice(-50);
    }
    persistStateAndSync();
    renderHome();
    renderSessionArena();
  }

  function closeSession() {
    stopExamTimer();
    app.session = null;
    renderSessionArena();
  }

  function gradeCurrentQuestion() {
    const s = app.session;
    if (!s || s.graded) return;
    const q = s.questions[s.index];
    const evalRes = window.NeuroEngine.evaluateAnswer(s.shuffledOptions, s.selectedIndices);
    const nowMs = Date.now();
    const prevRec = app.state.progress[q.id];
    const nextRec = window.NeuroEngine.classifyAttempt(prevRec, evalRes.isCorrect, s.confidence, nowMs);

    app.state.progress[q.id] = nextRec;
    s.graded = {
      ...evalRes,
      record: nextRec,
      nowMs
    };
    s.results.push({
      q,
      isCorrect: evalRes.isCorrect,
      confidence: s.confidence,
      status: nextRec.status
    });

    persistStateAndSync();
    renderHome();
    renderBank();
    renderLibrary();
    renderSessionArena();
  }

  function renderSessionArena() {
    const wrap = $('session-arena-wrap');
    const dash = $('home-dashboard');
    if (!wrap || !dash) return;

    if (!app.session) {
      wrap.classList.add('hidden');
      wrap.innerHTML = '';
      dash.classList.remove('hidden');
      return;
    }

    dash.classList.add('hidden');
    wrap.classList.remove('hidden');

    const s = app.session;
    if (s.finished) {
      const answered = s.results.length;
      const correct = s.results.filter((r) => r.isCorrect).length;
      const pct = answered > 0 ? Math.round((correct / answered) * 100) : 0;
      const blindspots = s.results.filter((r) => r.status === 'blindspot').length;
      const lucky = s.results.filter((r) => r.status === 'lucky').length;

      const bySec = { S1: { t: 0, c: 0 }, S2: { t: 0, c: 0 }, S3: { t: 0, c: 0 }, S4: { t: 0, c: 0 } };
      s.results.forEach((r) => {
        const sec = r.q.sectionId || 'S1';
        if (!bySec[sec]) bySec[sec] = { t: 0, c: 0 };
        bySec[sec].t += 1;
        if (r.isCorrect) bySec[sec].c += 1;
      });

      const secRows = Object.keys(bySec).map((secId) => {
        const row = bySec[secId];
        const sp = row.t > 0 ? Math.round((row.c / row.t) * 100) : null;
        return `
          <div class="radar-item">
            <div class="radar-head">
              <span class="radar-title">${escapeHtml(SECTION_LABELS[secId])}</span>
              <span class="pill ${sp === null ? '' : sp >= 85 ? 'pill-emerald' : sp >= 70 ? 'pill-amber' : 'pill-red'}">
                ${sp === null ? '0 preg.' : `${row.c}/${row.t} (${sp}%)`}
              </span>
            </div>
          </div>
        `;
      }).join('');

      wrap.innerHTML = `
        <div id="session-summary" class="card">
          <div class="section-heading">
            <span>🏁 Boletín Final • ${escapeHtml(s.title)}</span>
            <span class="pill ${pct >= 80 ? 'pill-emerald' : pct >= 65 ? 'pill-amber' : 'pill-red'}">${pct}% (${correct}/${answered})</span>
          </div>
          <div class="grid-3" style="margin-bottom: 14px;">
            <div class="radar-item"><strong>✅ Aciertos</strong><div>${correct} de ${answered}</div></div>
            <div class="radar-item"><strong>🔴 Puntos Ciegos</strong><div>${blindspots} (hipercorrección)</div></div>
            <div class="radar-item"><strong>🟡 Aciertos con duda</strong><div>${lucky} (repaso en 12h)</div></div>
          </div>
          <div style="margin-bottom: 14px;">${secRows}</div>
          <div style="display: flex; flex-wrap: wrap; gap: 10px;">
            <button type="button" id="summary-nih-btn" class="btn btn-emerald">🧘 Pausa Neural NIH (15s)</button>
            <button type="button" id="summary-restart-btn" class="btn btn-soft">🔁 Repetir modo</button>
            <button type="button" id="summary-exit-btn" class="btn btn-outline">⬅️ Volver al Radar</button>
          </div>
        </div>
      `;

      $('summary-nih-btn').addEventListener('click', openNihModal);
      $('summary-restart-btn').addEventListener('click', () => startStudySession(s.mode));
      $('summary-exit-btn').addEventListener('click', closeSession);
      return;
    }

    const q = s.questions[s.index];
    const reqCount = s.shuffledOptions.filter((o) => o[2] === true).length;
    const isMulti = reqCount > 1;
    const timerHtml = s.mode === 'exam55'
      ? `<div class="exam-timer-bar">
          <span>⏱️ Simulacro Oficial PR000309</span>
          <span id="exam-timer-clock" class="timer-clock ${s.timerSeconds <= 600 ? 'urgent' : ''}">${formatMMSS(s.timerSeconds)}</span>
        </div>`
      : '';

    const optionsHtml = s.shuffledOptions.map((opt, idx) => {
      const [letter, text, isCorrect] = opt;
      let cls = 'option-btn';
      if (s.graded) {
        const picked = s.selectedIndices.has(idx);
        if (picked && isCorrect) cls += ' correct';
        else if (picked && !isCorrect) cls += ' wrong';
        else if (!picked && isCorrect) cls += ' missed';
      } else if (s.selectedIndices.has(idx)) {
        cls += ' selected';
      }
      return `
        <button type="button" class="${cls}" data-opt-idx="${idx}" ${s.graded ? 'disabled' : ''}>
          <span class="opt-letter">${escapeHtml(letter)}</span>
          <span>${escapeHtml(text)}</span>
        </button>
      `;
    }).join('');

    let feedbackHtml = '';
    if (s.graded) {
      const rec = s.graded.record;
      let bannerCls = 'banner-mastered';
      let bannerMsg = '';
      if (rec.status === 'blindspot') {
        bannerCls = 'banner-blindspot';
        bannerMsg = '⚡ ¡HIPERCORRECCIÓN ACTIVADA! Estabas seguro y fallaste: lee el contraste abajo, tu cerebro lo grabará de por vida.';
      } else if (rec.status === 'gap') {
        bannerCls = 'banner-gap';
        bannerMsg = '🟠 Brecha detectada (tenías duda y fallaste): repasaremos este concepto pronto.';
      } else if (rec.status === 'lucky') {
        bannerCls = 'banner-lucky';
        bannerMsg = '🟡 Acertaste con duda: no la marcamos dominada aún para evitar falso dominio (próximo repaso en 12h).';
      } else {
        const days = Math.max(1, Math.round((rec.nextDueAt - s.graded.nowMs) / 86400000));
        bannerCls = 'banner-mastered';
        bannerMsg = `🟢 ¡Dominio Real Consolidado! Próximo repaso en ${days} día${days === 1 ? '' : 's'}.`;
      }

      const isLast = s.index >= s.questions.length - 1;
      feedbackHtml = `
        <div class="feedback-box">
          <div class="neuro-banner ${bannerCls}">${escapeHtml(bannerMsg)}</div>
          <div class="layer-card">
            <div class="layer-title">🔑 Pista del enunciado</div>
            <div>${escapeHtml(q.triggerClue)}</div>
          </div>
          <div class="layer-card layer-rule">
            <div class="layer-title">✅ Regla Mental Feynman</div>
            <div>${escapeHtml(q.mentalRule)}</div>
          </div>
          <div class="layer-card layer-exp">
            <div class="layer-title">💡 Explicación Oficial</div>
            <div>${escapeHtml(q.exp)}</div>
          </div>
          <div style="display:flex; flex-wrap:wrap; gap:10px; margin-top:4px;">
            <button type="button" id="arena-deep-btn" class="btn btn-outline">📖 Entender a fondo (${escapeHtml(q.subtopicId)})</button>
            <button type="button" id="arena-next-btn" class="btn btn-primary" style="flex:1;">
              ${isLast ? 'Ver boletín final 🏁' : 'Siguiente pregunta →'}
            </button>
          </div>
        </div>
      `;
    }

    wrap.innerHTML = `
      ${timerHtml}
      <div class="card">
        <div class="arena-header">
          <div>
            <strong>${escapeHtml(s.title)}</strong>
            <div class="muted" style="font-size:12.5px;">Pregunta ${s.index + 1} / ${s.questions.length}</div>
          </div>
          <div style="display:flex; gap:8px;">
            <button type="button" id="arena-nih-btn" class="btn btn-soft btn-sm">🧘 Pausa NIH (15s)</button>
            <button type="button" id="arena-exit-btn" class="btn btn-outline btn-sm">🚪 Salir</button>
          </div>
        </div>

        <div class="q-meta-row">
          <span class="pill pill-primary">${escapeHtml(q.id)} • ${escapeHtml(q.sectionId)} • ${escapeHtml(q.subtopicId)}</span>
          <span class="pill">${escapeHtml(SOURCE_LABELS[q.source] || q.source)}</span>
          ${isMulti ? `<span class="pill pill-amber">Selecciona ${reqCount} opciones</span>` : ''}
        </div>

        <p class="q-prompt">${escapeHtml(q.q)}</p>

        <div class="confidence-bar">
          <button type="button" id="conf-sure-btn" class="conf-pill ${s.confidence === 'sure' ? 'active-sure' : ''}" ${s.graded ? 'disabled' : ''}>
            🎯 Estoy seguro
          </button>
          <button type="button" id="conf-doubt-btn" class="conf-pill ${s.confidence === 'doubt' ? 'active-doubt' : ''}" ${s.graded ? 'disabled' : ''}>
            🤔 Tengo duda
          </button>
        </div>

        <div class="options-list">${optionsHtml}</div>

        ${isMulti && !s.graded ? `
          <div style="margin-top: 12px;">
            <button type="button" id="arena-confirm-multi-btn" class="btn btn-primary" style="width:100%;" ${s.selectedIndices.size === reqCount ? '' : 'disabled'}>
              ✅ Confirmar mis ${reqCount} respuestas (${s.selectedIndices.size}/${reqCount})
            </button>
          </div>
        ` : ''}

        ${feedbackHtml}
      </div>
    `;

    $('arena-exit-btn').addEventListener('click', closeSession);
    $('arena-nih-btn').addEventListener('click', openNihModal);

    $('conf-sure-btn').addEventListener('click', () => {
      if (s.graded) return;
      s.confidence = 'sure';
      renderSessionArena();
    });
    $('conf-doubt-btn').addEventListener('click', () => {
      if (s.graded) return;
      s.confidence = 'doubt';
      renderSessionArena();
    });

    wrap.querySelectorAll('[data-opt-idx]').forEach((btn) => {
      btn.addEventListener('click', () => {
        if (s.graded) return;
        const idx = Number(btn.getAttribute('data-opt-idx'));
        if (!isMulti) {
          s.selectedIndices = new Set([idx]);
          gradeCurrentQuestion();
        } else {
          if (s.selectedIndices.has(idx)) {
            s.selectedIndices.delete(idx);
          } else if (s.selectedIndices.size < reqCount) {
            s.selectedIndices.add(idx);
          } else {
            showToast(`Máximo ${reqCount} opciones. Desmarca una primero.`);
            return;
          }
          renderSessionArena();
        }
      });
    });

    const multiBtn = $('arena-confirm-multi-btn');
    if (multiBtn) {
      multiBtn.addEventListener('click', gradeCurrentQuestion);
    }

    if (s.graded) {
      $('arena-deep-btn').addEventListener('click', () => openDeepSheet(q.subtopicId, { skipPretest: true }));
      $('arena-next-btn').addEventListener('click', () => {
        if (s.index < s.questions.length - 1) {
          s.index += 1;
          s.shuffledOptions = window.NeuroEngine.shuffleQuestionOptions(s.questions[s.index]);
          s.selectedIndices = new Set();
          s.confidence = 'sure';
          s.graded = null;
          renderSessionArena();
          window.scrollTo({ top: 0, behavior: 'smooth' });
        } else {
          finishSession();
        }
      });
    }
  }

  function renderLibrary() {
    const grid = $('library-cards-grid');
    if (!grid || !app.library) return;
    const radar = window.NeuroEngine.computeRadar(app.questions, app.state.progress, Date.now());
    const qLower = app.libSearch.trim().toLowerCase();

    const filtered = app.library.topics.filter((t) => {
      if (app.libSectionFilter !== 'ALL' && t.sectionId !== app.libSectionFilter) return false;
      if (!qLower) return true;
      const hay = `${t.id} ${t.title} ${t.feynmanSummary} ${(t.keyPoints || []).join(' ')}`.toLowerCase();
      return hay.includes(qLower);
    });

    grid.innerHTML = filtered.map((t) => {
      const subStat = radar.subtopics[t.id];
      const badge = subStat
        ? `<span class="pill ${subStat.blindspots > 0 ? 'pill-red' : subStat.masteryPct >= 70 ? 'pill-emerald' : ''}">
            ${subStat.mastered}/${subStat.total} dominadas
          </span>`
        : `<span class="pill pill-primary">Estrategia</span>`;

      return `
        <div class="card" style="margin-bottom:0; display:flex; flex-direction:column; justify-content:space-between; gap:10px;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:8px;">
              <span class="pill pill-primary">${escapeHtml(t.id)} • ${escapeHtml(t.weightLabel)}</span>
              ${badge}
            </div>
            <h3 style="margin:0 0 6px; font-size:15.5px;">${escapeHtml(t.title)}</h3>
            <p class="muted" style="margin:0;">${escapeHtml(t.feynmanSummary.slice(0, 145))}…</p>
          </div>
          <button type="button" class="btn btn-soft btn-sm" data-open-sheet="${escapeHtml(t.id)}" data-skip-pretest="0">
            ${app.pretestEnabled && t.pretestQuestionId ? '⚡ Reto Pre-Test + Abrir Ficha' : '📖 Abrir Ficha Profunda'}
          </button>
        </div>
      `;
    }).join('') || '<div class="card">No se encontraron fichas con ese filtro.</div>';
  }

  function openDeepSheet(topicId, opts) {
    const topic = app.topicsById.get(topicId);
    const modal = $('deep-sheet-modal');
    const body = $('sheet-body');
    if (!topic || !modal || !body) return;

    const skipPretest = Boolean(opts && opts.skipPretest);
    const pretestQ = topic.pretestQuestionId ? app.questionsById.get(topic.pretestQuestionId) : null;

    if (app.pretestEnabled && !skipPretest && pretestQ) {
      renderSheetPretest(topic, pretestQ);
    } else {
      renderSheetFull(topic);
    }

    modal.classList.add('open');
    modal.setAttribute('aria-hidden', 'false');
    modal.querySelector('.bottom-sheet').scrollTop = 0;
  }

  function renderSheetPretest(topic, q) {
    const body = $('sheet-body');
    const shuffled = window.NeuroEngine.shuffleQuestionOptions(q);
    const reqCount = shuffled.filter((o) => o[2] === true).length;
    let selected = new Set();
    let conf = 'sure';
    let graded = false;

    function draw() {
      body.innerHTML = `
        <div class="sheet-header">
          <div>
            <span class="pill pill-amber">⚡ Reto Pre-Test UCLA • Subtema ${escapeHtml(topic.id)}</span>
            <h2 id="sheet-title" style="margin:8px 0 4px; font-size:18px;">${escapeHtml(topic.title)}</h2>
            <p class="muted" style="margin:0;">Intenta responder antes de leer la teoría para activar la memoria previa.</p>
          </div>
          <button type="button" id="sheet-close-btn" class="icon-btn" aria-label="Cerrar">✕</button>
        </div>

        <div class="card" style="background:var(--surface-2); box-shadow:none;">
          <p class="q-prompt">${escapeHtml(q.q)}</p>
          <div class="confidence-bar">
            <button type="button" id="pre-sure" class="conf-pill ${conf === 'sure' ? 'active-sure' : ''}" ${graded ? 'disabled' : ''}>🎯 Estoy seguro</button>
            <button type="button" id="pre-doubt" class="conf-pill ${conf === 'doubt' ? 'active-doubt' : ''}" ${graded ? 'disabled' : ''}>🤔 Tengo duda</button>
          </div>
          <div class="options-list">
            ${shuffled.map((opt, idx) => {
              let cls = 'option-btn';
              if (graded) {
                if (selected.has(idx) && opt[2]) cls += ' correct';
                else if (selected.has(idx) && !opt[2]) cls += ' wrong';
                else if (!selected.has(idx) && opt[2]) cls += ' missed';
              } else if (selected.has(idx)) {
                cls += ' selected';
              }
              return `
                <button type="button" class="${cls}" data-pre-idx="${idx}" ${graded ? 'disabled' : ''}>
                  <span class="opt-letter">${escapeHtml(opt[0])}</span>
                  <span>${escapeHtml(opt[1])}</span>
                </button>
              `;
            }).join('')}
          </div>
          ${reqCount > 1 && !graded ? `
            <button type="button" id="pre-confirm-btn" class="btn btn-primary" style="width:100%; margin-top:10px;" ${selected.size === reqCount ? '' : 'disabled'}>
              ✅ Confirmar (${selected.size}/${reqCount})
            </button>
          ` : ''}
          ${graded ? `
            <div class="feedback-box">
              <div class="layer-card layer-rule">
                <div class="layer-title">✅ Regla Mental</div>
                <div>${escapeHtml(q.mentalRule)}</div>
              </div>
            </div>
          ` : ''}
        </div>

        <div style="display:flex; flex-wrap:wrap; gap:10px;">
          <button type="button" id="pre-open-sheet-btn" class="btn btn-primary" style="flex:1;">
            ${graded ? '📖 Entrar a la Ficha Profunda →' : '⏭️ Revelar y pasar directo a la Ficha'}
          </button>
        </div>
      `;

      $('sheet-close-btn').addEventListener('click', closeDeepSheet);
      $('pre-open-sheet-btn').addEventListener('click', () => renderSheetFull(topic));

      $('pre-sure').addEventListener('click', () => { if (!graded) { conf = 'sure'; draw(); } });
      $('pre-doubt').addEventListener('click', () => { if (!graded) { conf = 'doubt'; draw(); } });

      function finalizePretest() {
        const res = window.NeuroEngine.evaluateAnswer(shuffled, selected);
        app.state.progress[q.id] = window.NeuroEngine.classifyAttempt(
          app.state.progress[q.id],
          res.isCorrect,
          conf,
          Date.now()
        );
        graded = true;
        persistStateAndSync();
        renderHome();
        draw();
      }

      body.querySelectorAll('[data-pre-idx]').forEach((btn) => {
        btn.addEventListener('click', () => {
          if (graded) return;
          const idx = Number(btn.getAttribute('data-pre-idx'));
          if (reqCount === 1) {
            selected = new Set([idx]);
            finalizePretest();
          } else {
            if (selected.has(idx)) selected.delete(idx);
            else if (selected.size < reqCount) selected.add(idx);
            draw();
          }
        });
      });

      const confBtn = $('pre-confirm-btn');
      if (confBtn) confBtn.addEventListener('click', finalizePretest);
    }

    draw();
  }

  function renderSheetFull(topic) {
    const body = $('sheet-body');
    const subCount = topic.id === '0.0'
      ? 20
      : app.questions.filter((q) => q.subtopicId === topic.id).length;

    const tbl = topic.comparisonTable || { headers: [], rows: [] };

    body.innerHTML = `
      <div class="sheet-header">
        <div>
          <span class="pill pill-primary">${escapeHtml(topic.id)} • ${escapeHtml(topic.weightLabel)}</span>
          <h2 id="sheet-title" style="margin:8px 0 0; font-size:19px;">${escapeHtml(topic.title)}</h2>
        </div>
        <button type="button" id="sheet-close-btn" class="icon-btn" aria-label="Cerrar">✕</button>
      </div>

      <div class="layer-card layer-rule" style="margin-bottom:12px;">
        <div class="layer-title">🎯 Síntesis Feynman</div>
        <div>${escapeHtml(topic.feynmanSummary)}</div>
      </div>

      <div style="font-weight:700; font-size:14px; margin-top:12px;">🗺️ Mapa Visual (Codificación Dual)</div>
      <div class="svg-diagram-box">${topic.visualDiagramSvg}</div>

      <div style="font-weight:700; font-size:14px; margin-top:12px;">📌 Puntos Clave del Examen</div>
      <ul class="bullet-list">
        ${(topic.keyPoints || []).map((pt) => `<li>${escapeHtml(pt)}</li>`).join('')}
      </ul>

      <div style="font-weight:700; font-size:14px; margin-top:14px;">📊 Tabla Comparativa</div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>${tbl.headers.map((h) => `<th>${escapeHtml(h)}</th>`).join('')}</tr>
          </thead>
          <tbody>
            ${tbl.rows.map((r) => `<tr>${r.map((c) => `<td>${escapeHtml(c)}</td>`).join('')}</tr>`).join('')}
          </tbody>
        </table>
      </div>

      <div style="font-weight:700; font-size:14px; margin-top:14px;">🏷️ Glosario Oficial Spanish-Modern</div>
      <div class="grid-2" style="margin:8px 0 12px;">
        ${(topic.spanishModernTerms || []).map((term) => `
          <div class="radar-item" style="margin-bottom:0;">
            <div style="font-size:12px; color:var(--text-muted);">${escapeHtml(term.en)}</div>
            <div style="font-weight:700;">→ ${escapeHtml(term.es)}</div>
          </div>
        `).join('')}
      </div>

      <div style="font-weight:700; font-size:14px; margin-top:12px;">🏢 Casos Reales de Google Cloud</div>
      <ul class="bullet-list">
        ${(topic.realCases || []).map((c) => `<li>${escapeHtml(c)}</li>`).join('')}
      </ul>

      <div class="layer-card" style="border-left-color:var(--red); margin-top:12px;">
        <div class="layer-title">⚠️ Trampas Frecuentes del Examen</div>
        <ul class="bullet-list" style="margin-bottom:0;">
          ${(topic.examTraps || []).map((tr) => `<li>${escapeHtml(tr)}</li>`).join('')}
        </ul>
      </div>

      <div style="margin-top:16px;">
        <button type="button" id="sheet-practice-btn" class="btn btn-primary" style="width:100%;">
          ${topic.id === '0.0'
            ? '🧭 Lanzar Diagnóstico Inicial (20 preg.)'
            : `🎯 Practicar todas las preguntas de este subtema (${subCount})`}
        </button>
      </div>
    `;

    $('sheet-close-btn').addEventListener('click', closeDeepSheet);
    $('sheet-practice-btn').addEventListener('click', () => {
      closeDeepSheet();
      if (topic.id === '0.0') {
        startStudySession('diagnostic');
      } else {
        startStudySession('subtopic', { subtopicId: topic.id });
      }
    });
  }

  function closeDeepSheet() {
    const modal = $('deep-sheet-modal');
    if (!modal) return;
    modal.classList.remove('open');
    modal.setAttribute('aria-hidden', 'true');
  }

  function renderMatrix() {
    if (!app.library) return;
    const qLower = app.matrixSearch.trim().toLowerCase();
    const spoilerCls = app.blindMode ? 'spoiler-blur' : '';

    const rebGrid = $('rebranding-grid');
    if (rebGrid) {
      const items = app.library.rebrandingDictionary.filter((r) =>
        !qLower || `${r.old} ${r.exam_es} ${r.tip}`.toLowerCase().includes(qLower)
      );
      rebGrid.innerHTML = items.map((r) => `
        <div class="radar-item" style="margin-bottom:0;">
          <div style="font-size:12px; color:var(--text-muted);">Antes: ${escapeHtml(r.old)}</div>
          <div class="${spoilerCls}" data-reveal-spoiler style="font-weight:700; color:var(--primary); margin:4px 0;">
            Examen ES: ${escapeHtml(r.exam_es)}
          </div>
          <div class="${spoilerCls} muted" data-reveal-spoiler style="font-size:12.5px;">${escapeHtml(r.tip)}</div>
        </div>
      `).join('') || '<div class="muted">Sin resultados.</div>';
    }

    const decGrid = $('decision-matrix-grid');
    if (decGrid) {
      const items = app.library.decisionMatrix.filter((d) =>
        !qLower || `${d.cat} ${d.trigger} ${d.pick} ${d.trap}`.toLowerCase().includes(qLower)
      );
      decGrid.innerHTML = items.map((d) => `
        <div class="radar-item" style="margin-bottom:0;">
          <span class="pill" style="margin-bottom:6px;">${escapeHtml(d.cat)}</span>
          <div style="font-weight:600; margin-bottom:6px;">Si dice X: ${escapeHtml(d.trigger)}</div>
          <div class="${spoilerCls}" data-reveal-spoiler style="font-weight:700; color:var(--emerald); margin-bottom:4px;">
            → Elige Y: ${escapeHtml(d.pick)}
          </div>
          <div class="${spoilerCls} muted" data-reveal-spoiler style="font-size:12.5px;">⚠️ ${escapeHtml(d.trap)}</div>
        </div>
      `).join('') || '<div class="muted">Sin resultados.</div>';
    }

    const pairGrid = $('confusion-pairs-grid');
    if (pairGrid) {
      const items = app.library.confusionPairs.filter((p) =>
        !qLower || `${p.title} ${p.description} ${p.rule} ${(p.versus || []).join(' ')}`.toLowerCase().includes(qLower)
      );
      pairGrid.innerHTML = items.map((p) => `
        <div class="weak-card">
          <div>
            <div style="font-weight:700; font-size:14.5px; margin-bottom:4px;">⚔️ ${escapeHtml(p.title)}</div>
            <div class="muted" style="font-size:13px; margin-bottom:6px;">${escapeHtml(p.description)}</div>
            <div class="${spoilerCls}" data-reveal-spoiler style="font-size:13px; font-weight:600; color:var(--primary);">
              ✅ Regla: ${escapeHtml(p.rule)}
            </div>
          </div>
          <button type="button" class="btn btn-soft btn-sm" data-pair-id="${escapeHtml(p.id)}">⚔️ Practicar este duelo</button>
        </div>
      `).join('') || '<div class="muted">Sin resultados.</div>';
    }

    const caseGrid = $('case-studies-grid');
    if (caseGrid) {
      const items = app.library.caseStudies.filter((c) =>
        !qLower || `${c.name} ${c.course} ${c.solution} ${c.impact}`.toLowerCase().includes(qLower)
      );
      caseGrid.innerHTML = items.map((c) => `
        <div class="radar-item" style="margin-bottom:0;">
          <div style="display:flex; justify-content:space-between; gap:6px; margin-bottom:4px;">
            <strong>${escapeHtml(c.name)}</strong>
            <span class="pill">${escapeHtml(c.course)}</span>
          </div>
          <div style="font-size:13px; font-weight:600; color:var(--primary); margin-bottom:4px;">${escapeHtml(c.solution)}</div>
          <div class="muted" style="font-size:12.5px;">${escapeHtml(c.impact)}</div>
        </div>
      `).join('') || '<div class="muted">Sin resultados.</div>';
    }
  }

  function renderBank() {
    const listEl = $('bank-list');
    const countPill = $('bank-count-pill');
    const moreWrap = $('bank-more-wrap');
    if (!listEl) return;

    const f = app.bankFilters;
    const qLower = f.search.trim().toLowerCase();

    const filtered = app.questions.filter((q) => {
      if (f.section !== 'ALL' && q.sectionId !== f.section) return false;
      if (f.subtopic !== 'ALL' && q.subtopicId !== f.subtopic) return false;
      if (f.source !== 'ALL' && q.source !== f.source) return false;
      const rec = app.state.progress[q.id];
      const st = rec && rec.status ? rec.status : 'unanswered';
      if (f.status !== 'ALL' && st !== f.status) return false;
      if (!qLower) return true;
      const hay = `${q.id} ${q.topic} ${q.q} ${q.triggerClue} ${q.mentalRule}`.toLowerCase();
      return hay.includes(qLower);
    });

    if (countPill) countPill.textContent = `${filtered.length} preguntas`;

    const slice = filtered.slice(0, f.limit);
    listEl.innerHTML = slice.map((q) => {
      const rec = app.state.progress[q.id];
      const st = rec && rec.status ? rec.status : 'unanswered';
      const sm = STATUS_META[st] || STATUS_META.unanswered;
      return `
        <div class="card" style="padding:14px;">
          <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:6px; margin-bottom:8px;">
            <div style="display:flex; flex-wrap:wrap; gap:6px;">
              <span class="pill pill-primary">${escapeHtml(q.id)} • ${escapeHtml(q.sectionId)} • ${escapeHtml(q.subtopicId)}</span>
              <span class="pill">${escapeHtml(SOURCE_LABELS[q.source] || q.source)}</span>
            </div>
            <span class="pill ${sm.cls}">${sm.label}</span>
          </div>
          <div style="font-weight:700; font-size:14px; margin-bottom:4px;">${escapeHtml(q.topic)}</div>
          <div style="font-size:14px; margin-bottom:10px;">${escapeHtml(q.q)}</div>
          <div style="display:flex; flex-wrap:wrap; gap:8px;">
            <button type="button" class="btn btn-primary btn-sm" data-practice-qid="${escapeHtml(q.id)}">🎯 Practicar pregunta</button>
            <button type="button" class="btn btn-outline btn-sm" data-open-sheet="${escapeHtml(q.subtopicId)}" data-skip-pretest="1">📖 Ver ficha ${escapeHtml(q.subtopicId)}</button>
          </div>
        </div>
      `;
    }).join('') || '<div class="card">No hay preguntas que coincidan con los filtros seleccionados.</div>';

    if (moreWrap) {
      moreWrap.classList.toggle('hidden', filtered.length <= slice.length);
    }
  }

  function renderPlan() {
    if (!app.library) return;
    const weeksEl = $('study-plan-weeks');
    const guideEl = $('official-guide-checklist');

    if (weeksEl) {
      weeksEl.innerHTML = app.library.studyPlanWeeks.map((w, idx) => {
        const key = `week_${idx}`;
        const item = app.state.checklist[key];
        const checked = Boolean(item && item.done);
        return `
          <label class="check-item">
            <input type="checkbox" data-check-key="${key}" ${checked ? 'checked' : ''}>
            <div>
              <div style="font-weight:700; font-size:14px;">${escapeHtml(w.week)} — ${escapeHtml(w.focus)}</div>
              <div class="muted" style="font-size:13px;"><strong>Meta:</strong> ${escapeHtml(w.goal)}</div>
              <div class="muted" style="font-size:12.5px;"><strong>Rutina:</strong> ${escapeHtml(w.daily)}</div>
            </div>
          </label>
        `;
      }).join('');
    }

    if (guideEl) {
      guideEl.innerHTML = app.library.officialChecklist.map((sec, sIdx) => `
        <div style="margin-bottom:14px;">
          <div style="font-weight:700; font-size:14.5px; margin-bottom:8px;">${escapeHtml(sec.section)}</div>
          ${sec.items.map((txt, iIdx) => {
            const key = `guide_${sIdx}_${iIdx}`;
            const item = app.state.checklist[key];
            const checked = Boolean(item && item.done);
            return `
              <label class="check-item">
                <input type="checkbox" data-check-key="${key}" ${checked ? 'checked' : ''}>
                <span style="font-size:13.5px;">${escapeHtml(txt)}</span>
              </label>
            `;
          }).join('')}
        </div>
      `).join('');
    }
  }

  function openNihModal() {
    const modal = $('nih-pause-modal');
    const circle = $('nih-countdown-circle');
    const caption = $('nih-caption');
    if (!modal || !circle) return;

    if (app.nihTimerHandle) clearInterval(app.nihTimerHandle);
    let left = 15;
    circle.textContent = String(left);
    if (caption) caption.textContent = 'Respira profundo. Deja que tu hipocampo consolide las reglas.';
    modal.classList.remove('hidden');
    modal.setAttribute('aria-hidden', 'false');

    app.nihTimerHandle = setInterval(() => {
      left -= 1;
      circle.textContent = String(Math.max(0, left));
      if (left <= 0) {
        clearInterval(app.nihTimerHandle);
        app.nihTimerHandle = null;
        circle.textContent = '✓';
        if (caption) caption.textContent = 'Consolidación completada (replay neural 20x). Ya puedes continuar.';
      }
    }, 1000);
  }

  function closeNihModal() {
    if (app.nihTimerHandle) {
      clearInterval(app.nihTimerHandle);
      app.nihTimerHandle = null;
    }
    const modal = $('nih-pause-modal');
    if (!modal) return;
    modal.classList.add('hidden');
    modal.setAttribute('aria-hidden', 'true');
  }

  function bindGlobalListeners() {
    document.querySelectorAll('[data-tab]').forEach((btn) => {
      btn.addEventListener('click', () => switchTab(btn.getAttribute('data-tab')));
    });

    document.querySelectorAll('.mode-card[data-mode]').forEach((btn) => {
      btn.addEventListener('click', () => startStudySession(btn.getAttribute('data-mode')));
    });

    document.body.addEventListener('click', (ev) => {
      const sheetBtn = ev.target.closest('[data-open-sheet]');
      if (sheetBtn) {
        const tid = sheetBtn.getAttribute('data-open-sheet');
        const skip = sheetBtn.getAttribute('data-skip-pretest') === '1';
        openDeepSheet(tid, { skipPretest: skip });
        return;
      }

      const trainBtn = ev.target.closest('[data-train-subtopic]');
      if (trainBtn) {
        startStudySession('subtopic', { subtopicId: trainBtn.getAttribute('data-train-subtopic') });
        return;
      }

      const pairBtn = ev.target.closest('[data-pair-id]');
      if (pairBtn) {
        startStudySession('confusion', { pairId: pairBtn.getAttribute('data-pair-id') });
        return;
      }

      const qBtn = ev.target.closest('[data-practice-qid]');
      if (qBtn) {
        const q = app.questionsById.get(qBtn.getAttribute('data-practice-qid'));
        if (q) startStudySession('single', { question: q });
        return;
      }

      const spoiler = ev.target.closest('[data-reveal-spoiler]');
      if (spoiler && app.blindMode) {
        spoiler.classList.toggle('revealed');
      }
    });

    const backdrop = $('deep-sheet-modal');
    if (backdrop) {
      backdrop.addEventListener('click', (ev) => {
        if (ev.target === backdrop) closeDeepSheet();
      });
    }

    const nihClose = $('nih-close-btn');
    if (nihClose) nihClose.addEventListener('click', closeNihModal);

    // Library controls
    const libSearch = $('lib-search-input');
    if (libSearch) {
      libSearch.addEventListener('input', (ev) => {
        app.libSearch = ev.target.value;
        renderLibrary();
      });
    }
    const pretestToggle = $('pretest-toggle-btn');
    if (pretestToggle) {
      pretestToggle.addEventListener('click', () => {
        app.pretestEnabled = !app.pretestEnabled;
        pretestToggle.classList.toggle('on', app.pretestEnabled);
        pretestToggle.setAttribute('aria-checked', String(app.pretestEnabled));
        renderLibrary();
      });
    }
    document.querySelectorAll('#lib-section-filters [data-lib-sec]').forEach((btn) => {
      btn.addEventListener('click', () => {
        app.libSectionFilter = btn.getAttribute('data-lib-sec');
        document.querySelectorAll('#lib-section-filters [data-lib-sec]').forEach((b) =>
          b.classList.toggle('active', b === btn)
        );
        renderLibrary();
      });
    });

    // Matrix controls
    const matrixSearch = $('matrix-search-input');
    if (matrixSearch) {
      matrixSearch.addEventListener('input', (ev) => {
        app.matrixSearch = ev.target.value;
        renderMatrix();
      });
    }
    const blindBtn = $('blind-mode-btn');
    if (blindBtn) {
      blindBtn.addEventListener('click', () => {
        app.blindMode = !app.blindMode;
        blindBtn.classList.toggle('on', app.blindMode);
        blindBtn.setAttribute('aria-checked', String(app.blindMode));
        renderMatrix();
      });
    }

    // Bank controls
    const bankSearch = $('bank-search-input');
    if (bankSearch) {
      bankSearch.addEventListener('input', (ev) => {
        app.bankFilters.search = ev.target.value;
        app.bankFilters.limit = 30;
        renderBank();
      });
    }
    const bankSub = $('bank-subtopic-select');
    if (bankSub) {
      window.NeuroEngine.SUBTOPIC_LIST.forEach((sub) => {
        const opt = document.createElement('option');
        opt.value = sub;
        opt.textContent = `Subtema ${sub}`;
        bankSub.appendChild(opt);
      });
      bankSub.addEventListener('change', (ev) => {
        app.bankFilters.subtopic = ev.target.value;
        app.bankFilters.limit = 30;
        renderBank();
      });
    }
    const bankSec = $('bank-section-select');
    if (bankSec) {
      bankSec.addEventListener('change', (ev) => {
        app.bankFilters.section = ev.target.value;
        app.bankFilters.limit = 30;
        renderBank();
      });
    }
    const bankSrc = $('bank-source-select');
    if (bankSrc) {
      bankSrc.addEventListener('change', (ev) => {
        app.bankFilters.source = ev.target.value;
        app.bankFilters.limit = 30;
        renderBank();
      });
    }
    document.querySelectorAll('#bank-status-filters [data-status]').forEach((btn) => {
      btn.addEventListener('click', () => {
        app.bankFilters.status = btn.getAttribute('data-status');
        app.bankFilters.limit = 30;
        document.querySelectorAll('#bank-status-filters [data-status]').forEach((b) =>
          b.classList.toggle('active', b === btn)
        );
        renderBank();
      });
    });
    const loadMoreBtn = $('bank-load-more-btn');
    if (loadMoreBtn) {
      loadMoreBtn.addEventListener('click', () => {
        app.bankFilters.limit += 30;
        renderBank();
      });
    }

    // Plan & Sync controls
    document.body.addEventListener('change', (ev) => {
      const cb = ev.target;
      if (cb && cb.matches && cb.matches('input[data-check-key]')) {
        const key = cb.getAttribute('data-check-key');
        app.state.checklist[key] = { done: cb.checked, updatedAt: Date.now() };
        persistStateAndSync();
      }
    });

    const syncNowBtn = $('sync-now-btn');
    if (syncNowBtn) {
      syncNowBtn.addEventListener('click', async () => {
        updateSyncIndicators('Sincronizando con GitHub Gist…');
        const res = await window.SyncEngine.syncNow({ localState: app.state });
        if (res.ok && res.state) {
          app.state = res.state;
          renderAll();
          showToast('☁️ Sincronización completada con éxito.');
          updateSyncIndicators();
        } else {
          showToast('No se pudo sincronizar (' + (res.reason || 'error') + ').');
          updateSyncIndicators();
        }
      });
    }

    const connectBtn = $('sync-connect-btn');
    if (connectBtn) {
      connectBtn.addEventListener('click', async () => {
        const hashRaw = ($('sync-hash-input').value || '').trim();
        let cfg = null;
        if (hashRaw) {
          const idx = hashRaw.indexOf('#sync=');
          const cleanHash = idx >= 0 ? hashRaw.slice(idx) : (hashRaw.startsWith('sync=') ? '#' + hashRaw : '#sync=' + hashRaw);
          cfg = window.SyncEngine.parseSyncHash(cleanHash);
        } else {
          const gistId = ($('sync-gist-id-input').value || '').trim();
          const token = ($('sync-token-input').value || '').trim();
          if (gistId && token) cfg = { gistId, token };
        }
        if (!cfg) {
          showToast('Pega un enlace #sync=... válido o ingresa Gist ID y Token.');
          return;
        }
        window.SyncEngine.configureGistSync(cfg);
        $('sync-hash-input').value = '';
        $('sync-gist-id-input').value = '';
        $('sync-token-input').value = '';
        const res = await window.SyncEngine.syncNow({ localState: app.state });
        if (res.ok && res.state) {
          app.state = res.state;
          renderAll();
          showToast('☁️ Gist conectado y sincronizado.');
        } else {
          updateSyncIndicators();
          showToast('Configuración guardada; sincronizará al tener red.');
        }
      });
    }

    const disconnectBtn = $('sync-disconnect-btn');
    if (disconnectBtn) {
      disconnectBtn.addEventListener('click', () => {
        window.SyncEngine.clearSyncConfig();
        updateSyncIndicators();
        showToast('🔌 Gist desconectado. Tus datos locales siguen intactos.');
      });
    }

    const exportBtn = $('export-backup-btn');
    if (exportBtn) {
      exportBtn.addEventListener('click', () => {
        const code = window.SyncEngine.exportBackupCode(app.state);
        const ta = $('backup-code-textarea');
        if (ta) {
          ta.value = code;
          ta.select();
        }
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(code).catch(() => {});
        }
        showToast('📤 Código de respaldo generado y copiado.');
      });
    }

    const importBtn = $('import-backup-btn');
    if (importBtn) {
      importBtn.addEventListener('click', () => {
        const ta = $('backup-code-textarea');
        const code = ta ? ta.value.trim() : '';
        const imported = window.SyncEngine.importBackupCode(code);
        if (!imported) {
          showToast('Código de respaldo inválido.');
          return;
        }
        app.state = window.SyncEngine.mergeStates(app.state, imported);
        persistStateAndSync();
        renderAll();
        showToast('📥 Respaldo fusionado correctamente sin pérdida de progreso.');
      });
    }
  }

  function renderAll() {
    updateCountdown();
    updateSyncIndicators();
    renderHome();
    renderLibrary();
    renderMatrix();
    renderBank();
    renderPlan();
  }

  async function boot() {
    initTheme();

    // Procesar enlace mágico #sync=... al arrancar y limpiar URL
    const hashConfig = window.SyncEngine.parseSyncHash(window.location.hash);
    if (hashConfig) {
      window.SyncEngine.configureGistSync(hashConfig);
      if (window.history && typeof window.history.replaceState === 'function') {
        window.history.replaceState(null, '', window.location.pathname + window.location.search);
      }
    }

    app.state = window.SyncEngine.loadLocalState();

    if ('serviceWorker' in navigator) {
      navigator.serviceWorker.register('./sw.js').catch(() => {});
    }

    try {
      const [qRes, libRes] = await Promise.all([
        fetch('./data/questions.json'),
        fetch('./data/library.json')
      ]);
      if (!qRes.ok || !libRes.ok) {
        throw new Error('Error cargando datos locales');
      }
      app.questions = await qRes.json();
      app.library = await libRes.json();
      app.questions.forEach((q) => app.questionsById.set(q.id, q));
      app.library.topics.forEach((t) => app.topicsById.set(t.id, t));
    } catch (err) {
      showToast('Error cargando el banco de estudio.');
      return;
    }

    bindGlobalListeners();
    renderAll();

    if (window.SyncEngine.getSyncConfig()) {
      const syncRes = await window.SyncEngine.syncNow({ localState: app.state });
      if (syncRes && syncRes.ok && syncRes.state) {
        app.state = syncRes.state;
        renderAll();
        if (hashConfig) showToast('☁️ iPhone sincronizado con tu Mac.');
      } else {
        updateSyncIndicators();
      }
    }
  }

  document.addEventListener('DOMContentLoaded', boot);
})();

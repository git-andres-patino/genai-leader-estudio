import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';
import NeuroEngine from '../js/neuro-engine.js';
import SyncEngine from '../js/sync-engine.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const HOUR_MS = 3600 * 1000;
const DAY_MS = 24 * HOUR_MS;

function makeQuestionsFixture() {
  const subtopicsBySection = {
    S1: ['1.1', '1.2', '1.3', '1.4'],
    S2: ['2.1', '2.2', '2.3', '2.4', '2.5'],
    S3: ['3.1', '3.2', '3.3'],
    S4: ['4.1', '4.2', '4.3']
  };
  const counts = { S1: 30, S2: 35, S3: 20, S4: 15 };
  const pairs = ['rag-vs-finetuning', 'ai-studio-vs-agent-studio', 'gems-vs-saved-info'];
  const questions = [];
  let num = 1;

  for (const [sectionId, total] of Object.entries(counts)) {
    const subs = subtopicsBySection[sectionId];
    for (let i = 0; i < total; i++) {
      const subtopicId = subs[i % subs.length];
      const isSample = num <= 25;
      questions.push({
        id: isSample ? `SQ-${num}` : `Q-${num}`,
        num,
        source: isSample ? 'sample' : 'slides',
        sectionId,
        subtopicId,
        confusionPairId: i % 2 === 0 ? pairs[i % pairs.length] : null,
        topic: `Tema ${subtopicId}`,
        q: `Pregunta ${num} sobre ${subtopicId}`,
        options: [
          ['A', `Opción A ${num}`, i % 4 === 0],
          ['B', `Opción B ${num}`, i % 4 === 1],
          ['C', `Opción C ${num}`, i % 4 === 2],
          ['D', `Opción D ${num}`, i % 4 === 3]
        ]
      });
      num += 1;
    }
  }
  return questions;
}

// ==========================================
// 1. NeuroEngine: classifyAttempt
// ==========================================
{
  const t0 = 1_700_000_000_000;

  // Default confidence = 'sure'
  const defWrong = NeuroEngine.classifyAttempt(null, false, undefined, t0);
  assert.equal(defWrong.status, 'blindspot');
  assert.equal(defWrong.lastConfidence, 'sure');

  // Quadrant 1: sure + wrong -> blindspot
  const q1 = NeuroEngine.classifyAttempt(null, false, 'sure', t0);
  assert.equal(q1.status, 'blindspot');
  assert.equal(q1.stage, 0);
  assert.equal(q1.attempts, 1);
  assert.equal(q1.wrongCount, 1);
  assert.equal(q1.highConfWrongCount, 1);
  assert.equal(q1.nextDueAt, t0);
  assert.equal(q1.lastReviewedAt, t0);
  assert.equal(q1.updatedAt, t0);

  // Quadrant 2: doubt + wrong -> gap
  const q2 = NeuroEngine.classifyAttempt(null, false, 'doubt', t0);
  assert.equal(q2.status, 'gap');
  assert.equal(q2.stage, 0);
  assert.equal(q2.attempts, 1);
  assert.equal(q2.wrongCount, 1);
  assert.equal(q2.highConfWrongCount, 0);
  assert.equal(q2.nextDueAt, t0);

  // Quadrant 3: doubt + correct -> lucky (NEVER mastered)
  const q3 = NeuroEngine.classifyAttempt(null, true, 'doubt', t0);
  assert.equal(q3.status, 'lucky');
  assert.equal(q3.stage, 0);
  assert.equal(q3.attempts, 1);
  assert.equal(q3.correctCount, 1);
  assert.equal(q3.nextDueAt, t0 + 12 * HOUR_MS);

  // Even after lucky, another doubt + correct STILL stays lucky (never mastered)
  const q3Again = NeuroEngine.classifyAttempt(q3, true, 'doubt', t0 + 13 * HOUR_MS);
  assert.equal(q3Again.status, 'lucky');
  assert.equal(q3Again.stage, 0);
  assert.equal(q3Again.attempts, 2);
  assert.equal(q3Again.correctCount, 2);

  // Quadrant 4: sure + correct -> mastered with spaced intervals 1d -> 3d -> 7d -> 14d -> 14d
  const m1 = NeuroEngine.classifyAttempt(null, true, 'sure', t0);
  assert.equal(m1.status, 'mastered');
  assert.equal(m1.stage, 1);
  assert.equal(m1.nextDueAt, t0 + 1 * DAY_MS);

  const m2 = NeuroEngine.classifyAttempt(m1, true, 'sure', t0 + 1 * DAY_MS);
  assert.equal(m2.status, 'mastered');
  assert.equal(m2.stage, 2);
  assert.equal(m2.nextDueAt, t0 + 1 * DAY_MS + 3 * DAY_MS);

  const m3 = NeuroEngine.classifyAttempt(m2, true, 'sure', t0 + 4 * DAY_MS);
  assert.equal(m3.status, 'mastered');
  assert.equal(m3.stage, 3);
  assert.equal(m3.nextDueAt, t0 + 4 * DAY_MS + 7 * DAY_MS);

  const m4 = NeuroEngine.classifyAttempt(m3, true, 'sure', t0 + 11 * DAY_MS);
  assert.equal(m4.status, 'mastered');
  assert.equal(m4.stage, 4);
  assert.equal(m4.nextDueAt, t0 + 11 * DAY_MS + 14 * DAY_MS);

  const m5 = NeuroEngine.classifyAttempt(m4, true, 'sure', t0 + 25 * DAY_MS);
  assert.equal(m5.status, 'mastered');
  assert.equal(m5.stage, 4);
  assert.equal(m5.nextDueAt, t0 + 25 * DAY_MS + 14 * DAY_MS);

  // If mastered fails with 'sure', resets to blindspot stage 0
  const demoted = NeuroEngine.classifyAttempt(m3, false, 'sure', t0 + 12 * DAY_MS);
  assert.equal(demoted.status, 'blindspot');
  assert.equal(demoted.stage, 0);
  assert.equal(demoted.highConfWrongCount, 1);
  assert.equal(demoted.attempts, 4);

  // Recovering from blindspot restarts mastered at stage 1
  const recovered = NeuroEngine.classifyAttempt(demoted, true, 'sure', t0 + 13 * DAY_MS);
  assert.equal(recovered.status, 'mastered');
  assert.equal(recovered.stage, 1);
  assert.equal(recovered.nextDueAt, t0 + 14 * DAY_MS);
}

// ==========================================
// 2. NeuroEngine: shuffleQuestionOptions & evaluateAnswer
// ==========================================
{
  const singleQ = {
    id: 'T-SINGLE',
    options: [
      ['A', 'Distractor 1', false],
      ['B', 'Respuesta correcta', true],
      ['C', 'Distractor 2', false],
      ['D', 'Distractor 3', false]
    ]
  };

  let seed = 42;
  const detRng = () => {
    seed = (seed * 1664525 + 1013904223) % 4294967296;
    return seed / 4294967296;
  };

  const shuffled = NeuroEngine.shuffleQuestionOptions(singleQ, detRng);
  assert.equal(shuffled.length, 4);
  assert.deepEqual(
    shuffled.map((o) => o[0]),
    ['A', 'B', 'C', 'D']
  );
  const correctIdx = shuffled.findIndex((o) => o[2] === true);
  assert.notEqual(correctIdx, -1);
  assert.equal(shuffled[correctIdx][1], 'Respuesta correcta');
  assert.equal(shuffled[correctIdx][3], 'B');

  const evalOk = NeuroEngine.evaluateAnswer(shuffled, [correctIdx]);
  assert.deepEqual(evalOk, {
    isCorrect: true,
    correctIndices: [correctIdx],
    requiredCount: 1
  });

  const wrongIdx = (correctIdx + 1) % 4;
  const evalBad = NeuroEngine.evaluateAnswer(shuffled, [wrongIdx]);
  assert.equal(evalBad.isCorrect, false);
  assert.equal(evalBad.requiredCount, 1);

  // Multi-select question (5 options, 2 correct)
  const multiQ = {
    id: 'T-MULTI',
    options: [
      ['A', 'Opción 1', false],
      ['B', 'Correcta 1', true],
      ['C', 'Opción 3', false],
      ['D', 'Correcta 2', true],
      ['E', 'Opción 5', false]
    ]
  };
  const shuffledMulti = NeuroEngine.shuffleQuestionOptions(multiQ, 99);
  assert.deepEqual(
    shuffledMulti.map((o) => o[0]),
    ['A', 'B', 'C', 'D', 'E']
  );
  const multiCorrect = shuffledMulti
    .map((o, idx) => (o[2] ? idx : -1))
    .filter((i) => i !== -1);
  assert.equal(multiCorrect.length, 2);

  // Partial selection fails
  const partialEval = NeuroEngine.evaluateAnswer(shuffledMulti, [multiCorrect[0]]);
  assert.equal(partialEval.isCorrect, false);
  assert.equal(partialEval.requiredCount, 2);

  // Over-selection fails
  const extraIdx = shuffledMulti.findIndex((o) => !o[2]);
  const overEval = NeuroEngine.evaluateAnswer(shuffledMulti, [...multiCorrect, extraIdx]);
  assert.equal(overEval.isCorrect, false);

  // Exact selection in reverse order passes
  const exactMulti = NeuroEngine.evaluateAnswer(shuffledMulti, [multiCorrect[1], multiCorrect[0]]);
  assert.equal(exactMulti.isCorrect, true);
  assert.deepEqual(exactMulti.correctIndices, multiCorrect);
  assert.equal(exactMulti.requiredCount, 2);
}

// ==========================================
// 3. NeuroEngine: computeRadar & buildStudySession
// ==========================================
{
  const questions = makeQuestionsFixture();
  const now = 1_700_000_000_000;

  // Empty progress -> all sections untested, topWeakSubtopics returns 3 least-covered
  const emptyRadar = NeuroEngine.computeRadar(questions, {}, now);
  assert.equal(emptyRadar.sections.S1.level, 'untested');
  assert.equal(emptyRadar.sections.S2.level, 'untested');
  assert.equal(emptyRadar.sections.S3.level, 'untested');
  assert.equal(emptyRadar.sections.S4.level, 'untested');
  assert.equal(emptyRadar.readinessScore, 0);
  assert.equal(emptyRadar.topWeakSubtopics.length, 3);

  // Populate progress to test levels & difficultyScore formula
  const progress = {};
  // S1: 10 answered, 9 mastered, 1 lucky -> 90% answeredMasteryPct -> 'meets'
  const s1Qs = questions.filter((q) => q.sectionId === 'S1');
  for (let i = 0; i < 9; i++) {
    progress[s1Qs[i].id] = {
      status: 'mastered',
      stage: 1,
      attempts: 1,
      wrongCount: 0,
      highConfWrongCount: 0,
      nextDueAt: now + DAY_MS,
      updatedAt: now
    };
  }
  progress[s1Qs[9].id] = {
    status: 'lucky',
    stage: 0,
    attempts: 1,
    wrongCount: 0,
    highConfWrongCount: 0,
    nextDueAt: now + 12 * HOUR_MS,
    updatedAt: now
  };

  // S2: 10 answered, 7 mastered, 3 gap -> 70% -> 'borderline'
  const s2Qs = questions.filter((q) => q.sectionId === 'S2');
  for (let i = 0; i < 7; i++) {
    progress[s2Qs[i].id] = {
      status: 'mastered',
      stage: 2,
      attempts: 2,
      wrongCount: 0,
      highConfWrongCount: 0,
      nextDueAt: now + 3 * DAY_MS,
      updatedAt: now
    };
  }
  for (let i = 7; i < 10; i++) {
    progress[s2Qs[i].id] = {
      status: 'gap',
      stage: 0,
      attempts: 1,
      wrongCount: 1,
      highConfWrongCount: 0,
      nextDueAt: now - 1000,
      updatedAt: now
    };
  }

  // S3: 4 answered, 1 mastered, 3 blindspot -> 25% -> 'risk'
  const s3Qs = questions.filter((q) => q.sectionId === 'S3');
  progress[s3Qs[0].id] = {
    status: 'mastered',
    stage: 1,
    attempts: 1,
    wrongCount: 0,
    highConfWrongCount: 0,
    nextDueAt: now - 500, // dueMastered!
    updatedAt: now
  };
  for (let i = 1; i < 4; i++) {
    progress[s3Qs[i].id] = {
      status: 'blindspot',
      stage: 0,
      attempts: 1,
      wrongCount: 1,
      highConfWrongCount: 1,
      nextDueAt: now - 1000,
      updatedAt: now
    };
  }

  // S4: 2 answered -> < 3 -> 'untested'
  const s4Qs = questions.filter((q) => q.sectionId === 'S4');
  progress[s4Qs[0].id] = {
    status: 'mastered',
    stage: 1,
    attempts: 1,
    wrongCount: 0,
    highConfWrongCount: 0,
    nextDueAt: now + DAY_MS,
    updatedAt: now
  };
  progress[s4Qs[1].id] = {
    status: 'mastered',
    stage: 1,
    attempts: 1,
    wrongCount: 0,
    highConfWrongCount: 0,
    nextDueAt: now + DAY_MS,
    updatedAt: now
  };

  const radar = NeuroEngine.computeRadar(questions, progress, now);
  assert.equal(radar.sections.S1.level, 'meets');
  assert.equal(radar.sections.S2.level, 'borderline');
  assert.equal(radar.sections.S3.level, 'risk');
  assert.equal(radar.sections.S4.level, 'untested');
  assert.equal(radar.sections.S3.blindspots, 3);
  assert.equal(radar.sections.S3.dueToday, 4);

  // Check exact weighted readiness:
  // S1: 9/30 * 100 * 0.30 = 9
  // S2: 7/35 * 100 * 0.35 = 7
  // S3: 1/20 * 100 * 0.20 = 1
  // S4: 2/15 * 100 * 0.15 = 2
  // Sum = 19
  assert.equal(Math.round(radar.readinessScore), 19);

  // Check difficultyScore formula on subtopic 3.1:
  // s3Qs[0] is subtopic 3.1 (dueMastered = 1), s3Qs[3] is subtopic 3.1 (blindspot = 1, wrong = 1)
  // 1*3.0 + 0*2.0 + 0*1.2 + 1*1.0 + 1*0.5 = 4.5
  assert.equal(radar.subtopics['3.1'].difficultyScore, 4.5);
  assert.equal(radar.topWeakSubtopics.length, 3);
  assert.ok(radar.topWeakSubtopics.every((s) => s.difficultyScore > 0));

  // Diagnostic session: 20 proportional (6, 7, 4, 3), prioritizing unanswered
  const diag = NeuroEngine.buildStudySession('diagnostic', questions, progress, { nowMs: now });
  assert.equal(diag.length, 20);
  const diagBySec = diag.reduce((acc, q) => ((acc[q.sectionId] = (acc[q.sectionId] || 0) + 1), acc), {});
  assert.deepEqual(diagBySec, { S1: 6, S2: 7, S3: 4, S4: 3 });
  assert.ok(diag.every((q) => !progress[q.id]), 'Diagnostic should pick unanswered questions first');

  // Exam55 session: 55 proportional (16, 19, 11, 9)
  const exam55 = NeuroEngine.buildStudySession('exam55', questions, progress, { nowMs: now });
  assert.equal(exam55.length, 55);
  const examBySec = exam55.reduce((acc, q) => ((acc[q.sectionId] = (acc[q.sectionId] || 0) + 1), acc), {});
  assert.deepEqual(examBySec, { S1: 16, S2: 19, S3: 11, S4: 9 });
  assert.equal(new Set(exam55.map((q) => q.id)).size, 55);

  // Weaknesses session: blindspots first, then gaps, then lucky
  const weak = NeuroEngine.buildStudySession('weaknesses', questions, progress, { count: 10, nowMs: now });
  assert.equal(weak.length, 10);
  assert.equal(progress[weak[0].id].status, 'blindspot');
  assert.equal(progress[weak[1].id].status, 'blindspot');
  assert.equal(progress[weak[2].id].status, 'blindspot');
  assert.equal(progress[weak[3].id].status, 'gap');
  assert.equal(progress[weak[6].id].status, 'lucky');

  // Confusion session: interleaves pairs
  const conf = NeuroEngine.buildStudySession('confusion', questions, progress, { count: 10, nowMs: now });
  assert.equal(conf.length, 10);
  assert.ok(conf.every((q) => Boolean(q.confusionPairId)));
  const distinctPairs = new Set(conf.map((q) => q.confusionPairId));
  assert.ok(distinctPairs.size >= 2);

  // Confusion filtered by pairId
  const confFiltered = NeuroEngine.buildStudySession('confusion', questions, progress, {
    pairId: 'rag-vs-finetuning',
    count: 5
  });
  assert.ok(confFiltered.length > 0 && confFiltered.length <= 5);
  assert.ok(confFiltered.every((q) => q.confusionPairId === 'rag-vs-finetuning'));

  // Daily session: due + new interleaved across sections
  const daily = NeuroEngine.buildStudySession('daily', questions, progress, { count: 10, nowMs: now });
  assert.equal(daily.length, 10);
  assert.equal(new Set(daily.map((q) => q.id)).size, 10);

  // Sample25 session
  const sample25 = NeuroEngine.buildStudySession('sample25', questions, progress);
  assert.equal(sample25.length, 25);
  assert.ok(sample25.every((q) => q.source === 'sample'));

  // Subtopic session
  const sub24 = NeuroEngine.buildStudySession('subtopic', questions, progress, { subtopicId: '2.4' });
  assert.ok(sub24.length > 0);
  assert.ok(sub24.every((q) => q.subtopicId === '2.4'));
}

// ==========================================
// 4. SyncEngine: createEmptyState & mergeStates
// ==========================================
{
  const empty = SyncEngine.createEmptyState();
  assert.deepEqual(empty, {
    version: 2,
    progress: {},
    checklist: {},
    sessions: [],
    updatedAt: 0
  });

  const iphoneState = {
    version: 2,
    updatedAt: 2000,
    progress: {
      'SQ-1': { status: 'mastered', stage: 1, attempts: 1, updatedAt: 1500 },
      'SQ-2': { status: 'blindspot', stage: 0, attempts: 1, updatedAt: 2000 }
    },
    checklist: {
      'week-1': { done: true, updatedAt: 1800 },
      'legacy-bool': true
    },
    sessions: Array.from({ length: 30 }, (_, i) => ({
      id: `sess-i-${i}`,
      mode: 'daily',
      completedAt: 1000 + i
    }))
  };

  const macState = {
    version: 2,
    updatedAt: 2500,
    progress: {
      'SQ-1': { status: 'mastered', stage: 2, attempts: 2, updatedAt: 2500 }, // newer on Mac
      'SQ-3': { status: 'gap', stage: 0, attempts: 1, updatedAt: 1200 } // only on Mac
    },
    checklist: {
      'week-1': { done: false, updatedAt: 1000 }, // older than iPhone
      'week-2': { done: true, updatedAt: 2400 },
      'legacy-bool': false // Mac has newer state.updatedAt (2500 > 2000)
    },
    sessions: [
      { id: 'sess-i-0', mode: 'daily', completedAt: 1000 }, // duplicate id
      ...Array.from({ length: 25 }, (_, i) => ({
        id: `sess-m-${i}`,
        mode: 'weaknesses',
        completedAt: 2000 + i
      }))
    ]
  };

  const merged = SyncEngine.mergeStates(iphoneState, macState);
  assert.equal(merged.version, 2);
  assert.equal(merged.progress['SQ-1'].stage, 2); // Mac won
  assert.equal(merged.progress['SQ-2'].status, 'blindspot'); // iPhone preserved
  assert.equal(merged.progress['SQ-3'].status, 'gap'); // Mac preserved
  assert.equal(merged.checklist['week-1'].done, true); // iPhone won (1800 > 1000)
  assert.equal(merged.checklist['week-2'].done, true);
  assert.equal(merged.checklist['legacy-bool'].done, false); // Mac boolean won (2500 > 2000)
  assert.equal(merged.sessions.length, 50); // union is 55 unique, capped to last 50
  assert.equal(merged.sessions[merged.sessions.length - 1].id, 'sess-m-24');
  assert.equal(merged.updatedAt, 2500);
}

// ==========================================
// 5. SyncEngine: encodeSyncPayload, parseSyncHash, backup codes
// ==========================================
{
  const payload = SyncEngine.encodeSyncPayload({ gistId: 'abc123gist', token: 'ghp_SecretToken99' });
  assert.equal(typeof payload, 'string');
  assert.ok(!payload.includes('+') && !payload.includes('/') && !payload.includes('='));

  const parsed1 = SyncEngine.parseSyncHash(`#sync=${payload}`);
  assert.deepEqual(parsed1, { gistId: 'abc123gist', token: 'ghp_SecretToken99' });

  const parsed2 = SyncEngine.parseSyncHash(`https://git-andres-patino.github.io/genai/#sync=${payload}`);
  assert.deepEqual(parsed2, { gistId: 'abc123gist', token: 'ghp_SecretToken99' });

  // Corrupt / invalid inputs never throw
  assert.equal(SyncEngine.parseSyncHash(''), null);
  assert.equal(SyncEngine.parseSyncHash(null), null);
  assert.equal(SyncEngine.parseSyncHash('#other=123'), null);
  assert.equal(SyncEngine.parseSyncHash('#sync=!!!not-base64!!!'), null);

  // Backup code UTF-8 safe round-trip
  const stateWithUtf8 = {
    version: 2,
    updatedAt: 9999,
    progress: {
      'SQ-1': { status: 'mastered', stage: 2, note: 'Español: áéíóúñ 🎯', updatedAt: 9999 }
    },
    checklist: { 'tema-1.1': { done: true, updatedAt: 9999 } },
    sessions: [{ id: 's1', mode: 'daily', completedAt: 9999 }]
  };
  const code = SyncEngine.exportBackupCode(stateWithUtf8);
  const restored = SyncEngine.importBackupCode(code);
  assert.deepEqual(restored.progress['SQ-1'], stateWithUtf8.progress['SQ-1']);
  assert.equal(restored.checklist['tema-1.1'].done, true);
  assert.equal(SyncEngine.importBackupCode('corrupt-code-%%%'), null);
}

// ==========================================
// 6. SyncEngine: LocalStorage + Gist Sync Controller (mocked)
// ==========================================
async function runAsyncSyncTests() {
  const store = new Map();
  const mockStorage = {
    getItem: (k) => (store.has(k) ? store.get(k) : null),
    setItem: (k, v) => store.set(k, String(v)),
    removeItem: (k) => store.delete(k)
  };

  SyncEngine.configureGistSync({ gistId: 'gist-42', token: 'tok-xyz' }, mockStorage);
  assert.deepEqual(SyncEngine.getSyncConfig(mockStorage), { gistId: 'gist-42', token: 'tok-xyz' });

  const localState = SyncEngine.createEmptyState();
  localState.updatedAt = 5000;
  localState.progress['SQ-1'] = { status: 'blindspot', stage: 0, attempts: 1, updatedAt: 5000 };
  SyncEngine.saveLocalState(localState, mockStorage);
  assert.equal(SyncEngine.loadLocalState(mockStorage).progress['SQ-1'].status, 'blindspot');

  // Offline / network failure sets pendingSync
  const failingFetch = async () => {
    throw new Error('Network unreachable');
  };
  const errRes = await SyncEngine.syncNow({ storage: mockStorage, fetchImpl: failingFetch });
  assert.equal(errRes.ok, false);
  assert.equal(errRes.pendingSync, true);

  // Online sync merges remote + local and PATCHes Gist
  const remoteState = {
    version: 2,
    updatedAt: 4000,
    progress: {
      'SQ-2': { status: 'mastered', stage: 1, attempts: 1, updatedAt: 4000 }
    },
    checklist: {},
    sessions: []
  };

  let patchBody = null;
  const okFetch = async (url, init = {}) => {
    assert.ok(url.includes('https://api.github.com/gists/gist-42'));
    if (!init.method || init.method === 'GET') {
      return {
        ok: true,
        status: 200,
        json: async () => ({
          files: {
            genai_leader_neuro_state: undefined,
            'genai_leader_neuro_state.json': { content: JSON.stringify(remoteState) }
          }
        })
      };
    }
    if (init.method === 'PATCH') {
      patchBody = JSON.parse(init.body);
      return { ok: true, status: 200, json: async () => ({}) };
    }
    throw new Error(`Unexpected method ${init.method}`);
  };

  const okRes = await SyncEngine.syncNow({ storage: mockStorage, fetchImpl: okFetch });
  assert.equal(okRes.ok, true);
  assert.equal(okRes.pushed, true);
  assert.ok(okRes.state.progress['SQ-1']);
  assert.ok(okRes.state.progress['SQ-2']);
  assert.ok(patchBody.files['genai_leader_neuro_state.json'].content);
  const pushedParsed = JSON.parse(patchBody.files['genai_leader_neuro_state.json'].content);
  assert.equal(pushedParsed.progress['SQ-1'].status, 'blindspot');
  assert.equal(pushedParsed.progress['SQ-2'].status, 'mastered');

  // scheduleAutoSync debounces rapid calls
  let fetchCalls = 0;
  const countFetch = async (url, init = {}) => {
    fetchCalls += 1;
    return okFetch(url, init);
  };
  SyncEngine.scheduleAutoSync({ delayMs: 25, storage: mockStorage, fetchImpl: countFetch });
  SyncEngine.scheduleAutoSync({ delayMs: 25, storage: mockStorage, fetchImpl: countFetch });
  SyncEngine.scheduleAutoSync({ delayMs: 25, storage: mockStorage, fetchImpl: countFetch });
  await new Promise((r) => setTimeout(r, 80));
  assert.ok(fetchCalls >= 1 && fetchCalls <= 2, `Expected debounced single sync (1 GET + up to 1 PATCH), got ${fetchCalls}`);
}

await runAsyncSyncTests();

// ==========================================
// 7. Browser <script> IIFE Simulation (no module/exports)
// ==========================================
{
  assert.ok(globalThis.NeuroEngine && typeof globalThis.NeuroEngine.classifyAttempt === 'function');
  assert.ok(globalThis.SyncEngine && typeof globalThis.SyncEngine.mergeStates === 'function');

  const browserCtx = {
    globalThis: null,
    console,
    setTimeout,
    clearTimeout,
    TextEncoder,
    TextDecoder,
    btoa,
    atob
  };
  browserCtx.globalThis = browserCtx;
  vm.createContext(browserCtx);

  const neuroSrc = fs.readFileSync(path.join(__dirname, '../js/neuro-engine.js'), 'utf8');
  const syncSrc = fs.readFileSync(path.join(__dirname, '../js/sync-engine.js'), 'utf8');
  vm.runInContext(neuroSrc, browserCtx);
  vm.runInContext(syncSrc, browserCtx);

  assert.equal(typeof browserCtx.NeuroEngine.computeRadar, 'function');
  assert.equal(typeof browserCtx.SyncEngine.encodeSyncPayload, 'function');
}

console.log('PASS: All NeuroEngine & SyncEngine unit tests passed.');

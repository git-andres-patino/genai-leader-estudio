(function (root, factory) {
  'use strict';
  const api = factory();
  root.NeuroEngine = api;
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  const HOUR_MS = 3600 * 1000;
  const DAY_MS = 24 * HOUR_MS;

  const SECTION_WEIGHTS = Object.freeze({
    S1: 0.30,
    S2: 0.35,
    S3: 0.20,
    S4: 0.15
  });

  const SECTION_ORDER = Object.freeze(['S1', 'S2', 'S3', 'S4']);

  const SUBTOPIC_LIST = Object.freeze([
    '1.1', '1.2', '1.3', '1.4',
    '2.1', '2.2', '2.3', '2.4', '2.5',
    '3.1', '3.2', '3.3',
    '4.1', '4.2', '4.3'
  ]);

  const SPACED_INTERVALS_DAYS = Object.freeze([1, 3, 7, 14]);
  const DISPLAY_LETTERS = Object.freeze(['A', 'B', 'C', 'D', 'E', 'F']);

  function round1(val) {
    return Math.round(val * 10) / 10;
  }

  function round2(val) {
    return Math.round(val * 100) / 100;
  }

  function createSeededRng(seed) {
    let a = seed >>> 0;
    return function () {
      a |= 0;
      a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function resolveRng(rngOrSeed) {
    if (typeof rngOrSeed === 'function') return rngOrSeed;
    if (typeof rngOrSeed === 'number' && Number.isFinite(rngOrSeed)) {
      return createSeededRng(rngOrSeed);
    }
    return Math.random;
  }

  /**
   * Clasifica un intento según la Matriz de Confianza (Efecto Hipercorrección + Espaciado).
   */
  function classifyAttempt(prevRecord, isCorrect, confidence, nowMs) {
    const ts = typeof nowMs === 'number' && Number.isFinite(nowMs) ? nowMs : Date.now();
    const conf = confidence === 'doubt' ? 'doubt' : 'sure';
    const correct = Boolean(isCorrect);
    const prev = prevRecord && typeof prevRecord === 'object' ? prevRecord : {};

    const attempts = (prev.attempts || 0) + 1;
    let correctCount = prev.correctCount || 0;
    let wrongCount = prev.wrongCount || 0;
    let highConfWrongCount = prev.highConfWrongCount || 0;

    let status;
    let stage = 0;
    let nextDueAt = ts;

    if (conf === 'sure' && !correct) {
      status = 'blindspot';
      stage = 0;
      wrongCount += 1;
      highConfWrongCount += 1;
      nextDueAt = ts;
    } else if (conf === 'doubt' && !correct) {
      status = 'gap';
      stage = 0;
      wrongCount += 1;
      nextDueAt = ts;
    } else if (conf === 'doubt' && correct) {
      // Bloquea ilusión de competencia: nunca pasa a 'mastered'
      status = 'lucky';
      stage = 0;
      correctCount += 1;
      nextDueAt = ts + 12 * HOUR_MS;
    } else {
      status = 'mastered';
      stage = Math.min(4, prev.status === 'mastered' ? (prev.stage || 1) + 1 : 1);
      correctCount += 1;
      const intervalDays = SPACED_INTERVALS_DAYS[stage - 1] || 14;
      nextDueAt = ts + intervalDays * DAY_MS;
    }

    return {
      status,
      stage,
      attempts,
      correctCount,
      wrongCount,
      highConfWrongCount,
      lastConfidence: conf,
      lastReviewedAt: ts,
      nextDueAt,
      updatedAt: ts
    };
  }

  /**
   * Baraja dinámicamente las opciones de una pregunta (simple o multiselección)
   * devolviendo [displayLetter, text, isCorrect, originalLetter].
   */
  function shuffleQuestionOptions(question, rng) {
    const rawOptions = question && Array.isArray(question.options) ? question.options : [];
    const copy = rawOptions.map((opt) => [opt[0], opt[1], Boolean(opt[2])]);
    const rand = resolveRng(rng);

    for (let i = copy.length - 1; i > 0; i--) {
      const j = Math.floor(rand() * (i + 1));
      const tmp = copy[i];
      copy[i] = copy[j];
      copy[j] = tmp;
    }

    return copy.map((opt, idx) => {
      const displayLetter = DISPLAY_LETTERS[idx] || String.fromCharCode(65 + idx);
      return [displayLetter, opt[1], opt[2], opt[0]];
    });
  }

  /**
   * Evalúa selección única o múltiple contra las opciones barajadas.
   */
  function evaluateAnswer(shuffledOptions, selectedIndices) {
    const opts = Array.isArray(shuffledOptions) ? shuffledOptions : [];
    const correctIndices = [];
    for (let i = 0; i < opts.length; i++) {
      if (opts[i] && opts[i][2] === true) {
        correctIndices.push(i);
      }
    }

    let rawSelected = [];
    if (selectedIndices instanceof Set) {
      rawSelected = Array.from(selectedIndices);
    } else if (Array.isArray(selectedIndices)) {
      rawSelected = selectedIndices;
    } else if (typeof selectedIndices === 'number') {
      rawSelected = [selectedIndices];
    }

    const selectedSet = new Set();
    for (let i = 0; i < rawSelected.length; i++) {
      const idx = rawSelected[i];
      if (Number.isInteger(idx) && idx >= 0 && idx < opts.length) {
        selectedSet.add(idx);
      }
    }

    const requiredCount = correctIndices.length;
    const isCorrect =
      requiredCount > 0 &&
      selectedSet.size === requiredCount &&
      correctIndices.every((idx) => selectedSet.has(idx));

    return {
      isCorrect,
      correctIndices,
      requiredCount
    };
  }

  function createSectionAcc(sectionId) {
    return {
      sectionId,
      weight: SECTION_WEIGHTS[sectionId] || 0,
      total: 0,
      answered: 0,
      unanswered: 0,
      mastered: 0,
      blindspots: 0,
      gaps: 0,
      lucky: 0,
      dueToday: 0,
      coveragePct: 0,
      masteryPct: 0,
      answeredMasteryPct: 0,
      accuracyPct: 0,
      level: 'untested'
    };
  }

  function createSubtopicAcc(subtopicId) {
    const secNum = String(subtopicId).split('.')[0];
    return {
      subtopicId,
      sectionId: `S${secNum}`,
      total: 0,
      answered: 0,
      unanswered: 0,
      mastered: 0,
      blindspots: 0,
      gaps: 0,
      lucky: 0,
      dueToday: 0,
      dueMastered: 0,
      wrongTotal: 0,
      coveragePct: 0,
      masteryPct: 0,
      difficultyScore: 0
    };
  }

  /**
   * Calcula el Radar completo por Secciones S1..S4 y el ranking de los 15 subtemas.
   */
  function computeRadar(questions, progressMap, nowMs) {
    const ts = typeof nowMs === 'number' && Number.isFinite(nowMs) ? nowMs : Date.now();
    const list = Array.isArray(questions) ? questions : [];
    const progress = progressMap && typeof progressMap === 'object' ? progressMap : {};

    const sections = {};
    for (const secId of SECTION_ORDER) {
      sections[secId] = createSectionAcc(secId);
    }

    const subtopics = {};
    for (const subId of SUBTOPIC_LIST) {
      subtopics[subId] = createSubtopicAcc(subId);
    }

    const overall = {
      total: 0,
      answered: 0,
      unanswered: 0,
      mastered: 0,
      blindspots: 0,
      gaps: 0,
      lucky: 0,
      dueToday: 0
    };

    for (let i = 0; i < list.length; i++) {
      const q = list[i];
      if (!q || !q.id) continue;

      const secId = SECTION_WEIGHTS[q.sectionId] !== undefined ? q.sectionId : 'S1';
      const subId = q.subtopicId || '1.1';
      if (!subtopics[subId]) {
        subtopics[subId] = createSubtopicAcc(subId);
      }

      const sec = sections[secId];
      const sub = subtopics[subId];
      const rec = progress[q.id];
      const hasAnswered = Boolean(rec && (rec.status || (rec.attempts || 0) > 0));
      const isDue = Boolean(rec && typeof rec.nextDueAt === 'number' && rec.nextDueAt <= ts);

      overall.total += 1;
      sec.total += 1;
      sub.total += 1;

      if (!hasAnswered) {
        overall.unanswered += 1;
        sec.unanswered += 1;
        sub.unanswered += 1;
        continue;
      }

      overall.answered += 1;
      sec.answered += 1;
      sub.answered += 1;
      sub.wrongTotal += rec.wrongCount || 0;

      if (isDue) {
        overall.dueToday += 1;
        sec.dueToday += 1;
        sub.dueToday += 1;
      }

      if (rec.status === 'mastered') {
        overall.mastered += 1;
        sec.mastered += 1;
        sub.mastered += 1;
        if (isDue) sub.dueMastered += 1;
      } else if (rec.status === 'blindspot') {
        overall.blindspots += 1;
        sec.blindspots += 1;
        sub.blindspots += 1;
      } else if (rec.status === 'gap') {
        overall.gaps += 1;
        sec.gaps += 1;
        sub.gaps += 1;
      } else if (rec.status === 'lucky') {
        overall.lucky += 1;
        sec.lucky += 1;
        sub.lucky += 1;
      }
    }

    let weightedSum = 0;
    let activeWeightSum = 0;

    for (const secId of SECTION_ORDER) {
      const sec = sections[secId];
      sec.coveragePct = sec.total > 0 ? round1((sec.answered / sec.total) * 100) : 0;
      sec.masteryPct = sec.total > 0 ? round1((sec.mastered / sec.total) * 100) : 0;
      sec.answeredMasteryPct = sec.answered > 0 ? round1((sec.mastered / sec.answered) * 100) : 0;
      sec.accuracyPct = sec.answered > 0 ? round1(((sec.mastered + sec.lucky) / sec.answered) * 100) : 0;

      if (sec.answered < 3) {
        sec.level = 'untested';
      } else if (sec.answeredMasteryPct >= 85) {
        sec.level = 'meets';
      } else if (sec.answeredMasteryPct >= 70) {
        sec.level = 'borderline';
      } else {
        sec.level = 'risk';
      }

      if (sec.total > 0) {
        activeWeightSum += sec.weight;
        weightedSum += sec.weight * ((sec.mastered / sec.total) * 100);
      }
    }

    const readinessScore = activeWeightSum > 0 ? round1(weightedSum / activeWeightSum) : 0;

    const rankedSubtopics = Object.values(subtopics).map((sub) => {
      sub.coveragePct = sub.total > 0 ? round1((sub.answered / sub.total) * 100) : 0;
      sub.masteryPct = sub.total > 0 ? round1((sub.mastered / sub.total) * 100) : 0;
      sub.difficultyScore = round2(
        sub.blindspots * 3.0 +
        sub.gaps * 2.0 +
        sub.lucky * 1.2 +
        sub.dueMastered * 1.0 +
        sub.wrongTotal * 0.5
      );
      return sub;
    });

    rankedSubtopics.sort((a, b) => {
      if (b.difficultyScore !== a.difficultyScore) return b.difficultyScore - a.difficultyScore;
      if (a.coveragePct !== b.coveragePct) return a.coveragePct - b.coveragePct;
      return a.subtopicId.localeCompare(b.subtopicId);
    });

    const withDifficulty = rankedSubtopics.filter((s) => s.difficultyScore > 0);
    let topWeakSubtopics;
    if (withDifficulty.length > 0) {
      topWeakSubtopics = withDifficulty.slice(0, 3);
    } else {
      topWeakSubtopics = rankedSubtopics
        .filter((s) => s.total > 0)
        .slice()
        .sort((a, b) => {
          if (a.coveragePct !== b.coveragePct) return a.coveragePct - b.coveragePct;
          if (b.total !== a.total) return b.total - a.total;
          return a.subtopicId.localeCompare(b.subtopicId);
        })
        .slice(0, 3);
    }

    return {
      sections,
      subtopics,
      rankedSubtopics,
      topWeakSubtopics,
      readinessScore,
      overall
    };
  }

  function interleaveByKey(items, keyFn) {
    const groups = new Map();
    for (let i = 0; i < items.length; i++) {
      const k = keyFn(items[i]) || '__none__';
      if (!groups.has(k)) groups.set(k, []);
      groups.get(k).push(items[i]);
    }
    const keys = Array.from(groups.keys());
    const result = [];
    let added = true;
    while (added) {
      added = false;
      for (let i = 0; i < keys.length; i++) {
        const bucket = groups.get(keys[i]);
        if (bucket.length > 0) {
          result.push(bucket.shift());
          added = true;
        }
      }
    }
    return result;
  }

  function selectProportional(questions, quotas, prioritizeFn, targetTotal) {
    const picked = [];
    const usedIds = new Set();

    for (const secId of SECTION_ORDER) {
      const quota = quotas[secId] || 0;
      if (quota <= 0) continue;
      const candidates = questions
        .filter((q) => q && q.sectionId === secId && !usedIds.has(q.id))
        .sort(prioritizeFn);

      for (let i = 0; i < Math.min(quota, candidates.length); i++) {
        picked.push(candidates[i]);
        usedIds.add(candidates[i].id);
      }
    }

    if (picked.length < targetTotal) {
      const remaining = questions
        .filter((q) => q && !usedIds.has(q.id))
        .sort(prioritizeFn);
      for (let i = 0; i < remaining.length && picked.length < targetTotal; i++) {
        picked.push(remaining[i]);
        usedIds.add(remaining[i].id);
      }
    }

    return picked;
  }

  function statusWeightForReview(rec, nowMs) {
    if (!rec || !rec.status) return 4; // unanswered
    if (rec.status === 'blindspot') return 0;
    if (rec.status === 'gap') return 1;
    if (rec.status === 'lucky') return 2;
    if (rec.status === 'mastered') {
      return typeof rec.nextDueAt === 'number' && rec.nextDueAt <= nowMs ? 3 : 5;
    }
    return 4;
  }

  /**
   * Construye sesiones de estudio adaptadas a cada modo neurocognitivo.
   */
  function buildStudySession(mode, questions, progressMap, opts) {
    const list = Array.isArray(questions) ? questions.filter(Boolean) : [];
    const progress = progressMap && typeof progressMap === 'object' ? progressMap : {};
    const options = opts && typeof opts === 'object' ? opts : {};
    const nowMs = typeof options.nowMs === 'number' ? options.nowMs : Date.now();
    const count = typeof options.count === 'number' && options.count > 0 ? options.count : 10;

    if (mode === 'diagnostic') {
      const diagRank = (a, b) => {
        const ra = progress[a.id];
        const rb = progress[b.id];
        const ua = ra && ra.status ? 1 : 0;
        const ub = rb && rb.status ? 1 : 0;
        if (ua !== ub) return ua - ub; // unanswered first
        const wa = statusWeightForReview(ra, nowMs);
        const wb = statusWeightForReview(rb, nowMs);
        if (wa !== wb) return wa - wb;
        return (a.num || 0) - (b.num || 0);
      };
      return selectProportional(list, { S1: 6, S2: 7, S3: 4, S4: 3 }, diagRank, 20);
    }

    if (mode === 'exam55') {
      const examRank = (a, b) => {
        const ra = progress[a.id];
        const rb = progress[b.id];
        const ua = ra && ra.status ? 1 : 0;
        const ub = rb && rb.status ? 1 : 0;
        if (ua !== ub) return ua - ub;
        return (a.num || 0) - (b.num || 0);
      };
      return selectProportional(list, { S1: 16, S2: 19, S3: 11, S4: 9 }, examRank, 55);
    }

    if (mode === 'sample25') {
      return list
        .filter((q) => q.source === 'sample')
        .slice()
        .sort((a, b) => (a.num || 0) - (b.num || 0));
    }

    if (mode === 'subtopic') {
      return list
        .filter((q) => q.subtopicId === options.subtopicId)
        .slice()
        .sort((a, b) => (a.num || 0) - (b.num || 0));
    }

    if (mode === 'weaknesses') {
      const radar = computeRadar(list, progress, nowMs);
      const subRankMap = new Map();
      radar.rankedSubtopics.forEach((s, idx) => subRankMap.set(s.subtopicId, idx));
      const topWeakIds = new Set(radar.topWeakSubtopics.map((s) => s.subtopicId));

      const bucketScore = (q) => {
        const rec = progress[q.id];
        if (rec && rec.status === 'blindspot') return 0;
        if (rec && rec.status === 'gap') return 1;
        if (rec && rec.status === 'lucky') return 2;
        if (topWeakIds.has(q.subtopicId) && (!rec || !rec.status)) return 3;
        if (topWeakIds.has(q.subtopicId)) return 4;
        if (!rec || !rec.status) return 5;
        return 6;
      };

      return list
        .slice()
        .sort((a, b) => {
          const ba = bucketScore(a);
          const bb = bucketScore(b);
          if (ba !== bb) return ba - bb;

          const ra = progress[a.id] || {};
          const rb = progress[b.id] || {};
          if (ba === 0) {
            const hDiff = (rb.highConfWrongCount || 0) - (ra.highConfWrongCount || 0);
            if (hDiff !== 0) return hDiff;
          }
          if (ba === 1) {
            const wDiff = (rb.wrongCount || 0) - (ra.wrongCount || 0);
            if (wDiff !== 0) return wDiff;
          }
          const subA = subRankMap.get(a.subtopicId) ?? 99;
          const subB = subRankMap.get(b.subtopicId) ?? 99;
          if (subA !== subB) return subA - subB;
          return (a.num || 0) - (b.num || 0);
        })
        .slice(0, count);
    }

    if (mode === 'confusion') {
      const reviewSort = (a, b) => {
        const wa = statusWeightForReview(progress[a.id], nowMs);
        const wb = statusWeightForReview(progress[b.id], nowMs);
        if (wa !== wb) return wa - wb;
        return (a.num || 0) - (b.num || 0);
      };

      if (options.pairId) {
        return list
          .filter((q) => q.confusionPairId === options.pairId)
          .sort(reviewSort)
          .slice(0, count);
      }

      const withPairs = list.filter((q) => Boolean(q.confusionPairId)).sort(reviewSort);
      const interleaved = interleaveByKey(withPairs, (q) => q.confusionPairId);
      if (interleaved.length >= count) {
        return interleaved.slice(0, count);
      }
      const used = new Set(interleaved.map((q) => q.id));
      const fallback = list.filter((q) => !used.has(q.id)).sort(reviewSort);
      return interleaved.concat(fallback).slice(0, count);
    }

    if (mode === 'daily') {
      const due = [];
      const fresh = [];
      const future = [];

      for (let i = 0; i < list.length; i++) {
        const q = list[i];
        const rec = progress[q.id];
        if (!rec || !rec.status) {
          fresh.push(q);
        } else if (typeof rec.nextDueAt === 'number' && rec.nextDueAt <= nowMs) {
          due.push(q);
        } else {
          future.push(q);
        }
      }

      due.sort((a, b) => {
        const wa = statusWeightForReview(progress[a.id], nowMs);
        const wb = statusWeightForReview(progress[b.id], nowMs);
        if (wa !== wb) return wa - wb;
        return (progress[a.id].nextDueAt || 0) - (progress[b.id].nextDueAt || 0);
      });

      const dueInterleaved = interleaveByKey(due, (q) => q.sectionId);
      const freshInterleaved = interleaveByKey(fresh, (q) => q.sectionId);

      const minFreshSlots = freshInterleaved.length > 0 ? Math.min(freshInterleaved.length, Math.max(2, Math.floor(count * 0.4))) : 0;
      const maxDueSlots = Math.min(dueInterleaved.length, count - minFreshSlots);

      const picked = [];
      const used = new Set();

      // Mix due + new interleaved
      const dueSlice = dueInterleaved.slice(0, maxDueSlots);
      const freshSlice = freshInterleaved.slice(0, count - dueSlice.length);
      const maxLen = Math.max(dueSlice.length, freshSlice.length);

      for (let i = 0; i < maxLen && picked.length < count; i++) {
        if (i < dueSlice.length && !used.has(dueSlice[i].id)) {
          picked.push(dueSlice[i]);
          used.add(dueSlice[i].id);
        }
        if (picked.length < count && i < freshSlice.length && !used.has(freshSlice[i].id)) {
          picked.push(freshSlice[i]);
          used.add(freshSlice[i].id);
        }
      }

      if (picked.length < count) {
        const leftovers = dueInterleaved.slice(maxDueSlots)
          .concat(freshInterleaved.slice(freshSlice.length))
          .concat(future.sort((a, b) => (progress[a.id].nextDueAt || 0) - (progress[b.id].nextDueAt || 0)));
        for (let i = 0; i < leftovers.length && picked.length < count; i++) {
          if (!used.has(leftovers[i].id)) {
            picked.push(leftovers[i]);
            used.add(leftovers[i].id);
          }
        }
      }

      return picked;
    }

    return list.slice(0, count);
  }

  return {
    SECTION_WEIGHTS,
    SECTION_ORDER,
    SUBTOPIC_LIST,
    SPACED_INTERVALS_DAYS,
    classifyAttempt,
    shuffleQuestionOptions,
    evaluateAnswer,
    computeRadar,
    buildStudySession
  };
});

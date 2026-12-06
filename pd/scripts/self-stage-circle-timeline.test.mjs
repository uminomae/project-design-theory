import { readFile } from 'node:fs/promises';
import assert from 'node:assert/strict';
import { test } from 'node:test';

const source = await readFile(new URL('../src/self-stage-circle-timeline.js', import.meta.url), 'utf8');
const { stageSectors, createExampleEvents, stageAtAge } = await import('data:text/javascript,' + encodeURIComponent(source));
const data = JSON.parse(await readFile(new URL('../reader/self-stage-circle.json', import.meta.url), 'utf8'));
const sectors = stageSectors(data.stages);
const events = createExampleEvents(sectors, data.timeline);
const between = (start, end) => events.filter(e => e.age >= start && e.age < end);
const counts = (start, end) => between(start, end).reduce((n, e) => {
  n.set(e.stage, (n.get(e.stage) || 0) + 1);
  return n;
}, new Map());
const peak = map => [...map].sort((a, b) => b[1] - a[1])[0][0];

test('the same fictional scenes stay inside the named stage sectors', () => {
  assert.deepEqual(createExampleEvents(sectors, data.timeline), events);
  assert.deepEqual(sectors.map(s => s.stage), ['1', '2', '2/3', '3', '3/4', '4', '4/5', '5', '5/6', '6']);
  const byStage = new Map(sectors.map(s => [s.stage, s]));
  for (const event of events) {
    const s = byStage.get(event.stage);
    assert.ok(event.angle > s.from && event.angle < s.to);
    assert.equal(event.outline, event.stage === '1');
    assert.ok(event.age >= 0 && event.age < 50);
  }
});

test('the stated milestones are centers rather than stage transition dates', () => {
  for (const { age, stage } of data.timeline.milestones) {
    assert.equal(peak(counts(Math.max(0, age - .25), Math.min(50, age + .25))), stage);
  }
  for (const start of [23.5, 24.5, 25.5]) assert.equal(peak(counts(start, start + 1)), '4');
  const at50 = counts(49, 50);
  assert.deepEqual(sectors.filter(s => at50.has(s.stage)).map(s => s.stage), sectors.map(s => s.stage));
  assert.equal(peak(at50), '6');
});

test('ordinary transitions overlap across multiple years rather than jumping between bands', () => {
  for (const age of [18, 19, 20, 21]) {
    const slice = counts(age, age + 1);
    for (const stage of ['3/4', '4']) assert.ok(slice.get(stage) >= 96 * .17);
  }
  assert.equal(peak(counts(18, 20)), '3/4');
  assert.equal(peak(counts(20, 22)), '4');
  const countsInEarlierSector = Array.from({ length: 16 }, (_, i) => counts(18 + i / 4, 18.25 + i / 4).get('3/4'));
  assert.ok(countsInEarlierSector.some((n, i, all) => i > 0 && n > all[i - 1]));
});

test('an earlier view can form a cluster, thin out, and reappear in the ordinary distribution', () => {
  const first = counts(17, 18), quieter = counts(18, 19), returning = counts(20, 21);
  assert.equal(peak(first), '3/4');
  assert.equal(peak(returning), '4');
  assert.ok(first.get('3') >= 18 && returning.get('3') >= 18);
  assert.ok(quieter.get('3') > 0 && quieter.get('3') < Math.min(first.get('3'), returning.get('3')) / 2);
});

test('later views are already visible while earlier milestones still form the center', () => {
  const early = counts(10, 12), approaching = counts(13, 15), after = counts(15, 17);
  assert.equal(peak(early), '3');
  assert.equal(peak(approaching), '3/4');
  assert.ok(early.get('4') > 0 && early.get('4') < approaching.get('4'));
  assert.ok(approaching.get('4') < after.get('4'));
  assert.ok(counts(21, 23).get('5') > 0);
  assert.ok(counts(27, 29).get('5') < counts(30, 32).get('5'));
});

test('35–38 redistributes points without adding observations', () => {
  const before = counts(32, 35), during = counts(35, 38), after = counts(38, 41);
  const total = n => [...n.values()].reduce((a, b) => a + b, 0);
  assert.equal(total(before), 288);
  assert.equal(total(during), total(before));
  assert.equal(total(after), total(before));
  assert.equal(peak(before), '4/5');
  assert.equal(peak(after), '5');
  const spread = [...during.values()];
  assert.equal(spread.length, 7);
  assert.ok(Math.min(...spread) / Math.max(...spread) >= .8);
  for (let age = 35; age < 38; age += .25) {
    const slice = counts(age, age + .25);
    assert.ok(slice.get('4/5') > 0);
    assert.equal(slice.size, 7);
  }
  const movingPeaks = new Set(Array.from({ length: 11 }, (_, i) =>
    peak(counts(35.25 + i / 4, 35.5 + i / 4))));
  assert.equal(movingPeaks.size, 6);
  assert.ok(!movingPeaks.has('4/5'));
});

test('every normal slice keeps a trace of each earlier sector', () => {
  for (let age = 0; age < 50; age += .25) {
    const slice = counts(age, age + .25);
    assert.equal(between(age, age + .25).length, 24);
    const anchor = data.timeline.milestones.findLast(m => m.age <= age);
    const through = sectors.findIndex(s => s.stage === anchor.stage);
    for (const { stage } of sectors.slice(0, through + 1)) assert.ok(slice.has(stage));
  }
});

test('playback selects the stage whose milestone is nearest the cloud center', () => {
  for (const { age, stage } of data.timeline.milestones) assert.equal(stageAtAge(data.timeline, age), stage);
  const { from, to } = data.timeline.revisiting;
  const plural = data.timeline.milestones.find(m => m.age === from).stage;
  for (let age = from; age < to; age += .25) assert.equal(stageAtAge(data.timeline, age), plural);
});

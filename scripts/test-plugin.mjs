import assert from "node:assert/strict";
import { readFileSync, statSync } from "node:fs";
import path from "node:path";
import vm from "node:vm";

// Independent oracle: transcribed from the reviewed Step, not the package catalog.
const expected = {
  move: "M", crop: "Shift+C", rotate: "Shift+R", scale: "Shift+S",
  paintbrush: "P", pencil: "N", eraser: "Shift+E", "bucket-fill": "Shift+B",
  gradient: "G", "color-picker": "O", text: "T", "rectangle-select": "R",
  "ellipse-select": "E", "free-select": "F", "fuzzy-select": "U",
  "select-all": "Ctrl+A", "select-none": "Ctrl+Shift+A", "select-invert": "Ctrl+I",
  undo: "Ctrl+Z", redo: "Ctrl+Y", cut: "Ctrl+X", copy: "Ctrl+C", paste: "Ctrl+V",
  "zoom-in": "Shift+=", "zoom-out": "-", "zoom-100": "1", "zoom-fit": "Ctrl+Shift+J",
  "new-image": "Ctrl+N", open: "Ctrl+O", save: "Ctrl+S", export: "Ctrl+E",
  "new-layer": "Ctrl+Shift+N", "duplicate-layer": "Ctrl+Shift+D",
  "swap-colors": "X", "default-colors": "D", "quick-mask": "Shift+Q",
  "save-as": "Ctrl+Shift+S", "export-as": "Ctrl+Shift+E",
  "brush-size-decrease": "[", "brush-size-increase": "]",
  "brush-opacity-decrease": "Shift+,", "brush-opacity-increase": "Shift+.",
  "layer-select-above": "PgUp", "layer-select-below": "PgDown",
  "brush-size-reset": "\\", "toggle-selection-outline": "Ctrl+T",
  "open-as-layers": "Ctrl+Alt+O", "duplicate-image": "Ctrl+D",
  "layer-select-top": "Home", "layer-select-bottom": "End",
  "fill-foreground": "Ctrl+,", "fill-background": "Ctrl+.", "fill-pattern": "Ctrl+;",
  "clear-selected-pixels": "Delete", "copy-visible": "Ctrl+Shift+C",
  "paste-as-new-image": "Ctrl+Shift+V", "paste-in-place": "Ctrl+Alt+V",
  paths: "B", "select-by-color": "Shift+O", clone: "C", heal: "H", flip: "Shift+F",
  align: "Q", perspective: "Shift+P", "unified-transform": "Shift+T",
  measure: "Shift+M", warp: "W", "toggle-guides": "Ctrl+Shift+T",
  "toggle-rulers": "Ctrl+Shift+R", "toggle-fullscreen": "F11",
  airbrush: "A", ink: "K", "mypaint-brush": "Y", smudge: "S",
  "dodge-burn": "Shift+D", "blur-sharpen": "Shift+U", "scissors-select": "I",
  "zoom-tool": "Z", shear: "Shift+H", "transform-3d": "Shift+W",
  "cage-transform": "Shift+G", "handle-transform": "Shift+L",
  "brush-size-decrease-10": "Shift+[", "brush-size-increase-10": "Shift+]",
  "brush-opacity-decrease-10": "Ctrl+Shift+,", "brush-opacity-increase-10": "Ctrl+Shift+.",
  "zoom-25": "Shift+3", "zoom-50": "Shift+2", "zoom-200": "2", "zoom-400": "3",
  "center-canvas": "Shift+J", "fit-window-to-image": "Ctrl+J",
  "strong-undo": "Ctrl+Shift+Z", "strong-redo": "Ctrl+Shift+Y",
  "action-search": "/", "open-layers-panel": "Ctrl+L",
  "open-toolbox": "Ctrl+B", "open-brushes-panel": "Ctrl+Shift+B",
  "open-gradients-panel": "Ctrl+G", "open-patterns-panel": "Ctrl+Shift+P",
  "zoom-6-25": "Shift+5", "zoom-12-5": "Shift+4", "zoom-800": "4", "zoom-1600": "5",
  "revert-zoom": "`", "reset-view-orientation": "Shift+1",
  "offset-filter": "Ctrl+Shift+O", "reshow-last-filter": "Ctrl+Shift+F",
  "repeat-last-filter": "Ctrl+F", "image-properties": "Alt+Enter",
  "open-as-link-layer": "Ctrl+Alt+Shift+O", "merge-visible-layers": "Ctrl+M",
  "selection-from-path": "Shift+V", "last-tool": "Shift+X",
  "previous-swatch-color": "9", "next-swatch-color": "0",
  "cut-and-float": "Ctrl+Shift+L", "anchor-floating": "Ctrl+H", "show-in-file-manager": "Ctrl+Alt+F",
};
const expectedWarnings = new Map([
  ["clear-selected-pixels", "Delete · 선택이 없으면 활성 레이어나 마스크 전체의 픽셀이 지워질 수 있습니다."],
  ["repeat-last-filter", "Ctrl+F · 마지막 설정으로 필터를 즉시 적용합니다."],
  ["cut-and-float", "Ctrl+Shift+L · 선택 픽셀을 즉시 잘라내어 띄웁니다."],
  ["anchor-floating", "Ctrl+H · 떠 있는 내용을 연결된 대상에 즉시 합칩니다."],
]);
const root = process.argv[2];
const plugin = "com.ulanzi.ulanzistudio.ulanzigimp";
const read = (file) => readFileSync(path.join(root, file), "utf8");
const manifest = JSON.parse(read("manifest.json"));
const catalog = JSON.parse(read("catalog/actions.json"));
assert.equal(path.basename(path.resolve(root)), "com.ulanzi.ulanzigimp.ulanziPlugin");
assert.equal(manifest.UUID, plugin);
assert.equal(manifest.Version, "0.6.0");
assert.equal(manifest.Type, "JavaScript");
assert.equal(manifest.CodePath, "plugin/app.html");
assert.deepEqual(manifest.OS, [{ Platform: "windows", MinimumVersion: "10" }]);
assert.deepEqual(manifest.Actions.map((a) => a.UUID).sort(),
  Object.keys(expected).map((slug) => `${plugin}.${slug}`).sort());
assert.equal(new Set(manifest.Actions.map((a) => a.Name)).size, Object.keys(expected).length);
assert.deepEqual(catalog.map(([slug]) => slug).sort(), Object.keys(expected).sort());
for (const [slug, group, title, gimpKey, studioKey] of catalog) {
  const action = manifest.Actions.find(({ UUID }) => UUID === `${plugin}.${slug}`);
  assert.equal(action.Name, `${group} · ${title}`);
  assert.equal(action.Tooltip, expectedWarnings.get(slug) ?? `GIMP 3.2.2: ${gimpKey}`);
  assert.equal(studioKey, expected[slug]);
  assert.deepEqual(action.Controllers, ["Keypad"]);
  assert.deepEqual(action.Devices, ["D200H"]);
  assert.equal(action.SupportedInMultiActions, false);
  assert.equal(action.States[0].Name, title);
}
const assets = [manifest.Icon, manifest.CategoryIcon,
  ...manifest.Actions.flatMap((a) => [a.Icon, ...a.States.map((s) => s.Image)])];
for (const asset of new Set(assets)) {
  assert(statSync(path.join(root, asset)).isFile());
  assert.equal(readFileSync(path.join(root, asset)).subarray(0, 8).toString("hex"),
    "89504e470d0a1a0a");
}
assert.match(read("libs/LICENSE"), /Apache License/);

const attempts = [];
const calls = [];
const sockets = [];
const pending = new Map();
let timer = 0;
const schedule = (fn) => { pending.set(++timer, fn); return timer; };
const cancel = (id) => pending.delete(id);
class WebSocket {
  static CONNECTING = 0;
  static OPEN = 1;
  static CLOSED = 3;
  readyState = WebSocket.CONNECTING;
  constructor(url) {
    assert.equal(url, "ws://127.0.0.1:3906");
    sockets.push(this);
  }
  send(text) {
    const frame = JSON.parse(text);
    attempts.push(frame);
    assert.equal(this.readyState, WebSocket.OPEN);
  }
  close() {
    this.readyState = WebSocket.CLOSED;
    this.onclose?.({});
  }
  open() {
    this.readyState = WebSocket.OPEN;
    this.onopen();
  }
}
const window = { location: { search: "?language=en" } };
const ctx = vm.createContext({
  window, location: window.location, console: { log() {}, warn() {}, error() {} },
  URL, URLSearchParams, Blob, Worker: class {}, WebSocket,
  setTimeout: schedule, clearTimeout: cancel, setInterval: schedule, clearInterval: cancel,
  logHotkey: (key) => calls.push(key),
});
const scripts = [...read(manifest.CodePath).matchAll(/<script src="([^"]+)"><\/script>/g)]
  .map(([, src]) => path.posix.normalize(path.posix.join("plugin", src)));
assert.deepEqual(scripts, [
  "libs/js/constants.js", "libs/js/eventEmitter.js", "libs/js/timers.js",
  "libs/js/utils.js", "libs/js/ulanziApi.js", "plugin/actions.js", "plugin/app.js",
]);
for (const file of scripts) {
  vm.runInContext(read(file), ctx, { filename: file, timeout: 1000 });
  if (file === "libs/js/ulanziApi.js") {
    vm.runInContext(`
      const originalHotkey = $UD.hotkey;
      $UD.hotkey = function (key) { logHotkey(key); return originalHotkey.call(this, key); };
    `, ctx, { timeout: 1000 });
  }
}
const api = vm.runInContext("$UD", ctx);
const verify = (fn, keys) => {
  const i = calls.length;
  const j = attempts.length;
  fn();
  assert.deepEqual(calls.slice(i), keys);
  assert.deepEqual(attempts.slice(j).filter((f) => f.cmd === "hotkey")
    .map((f) => f.keylist), keys);
};
const move = `${plugin}.move`;
const send = (cmd, uuid, extra = {}) => sockets.at(-1).onmessage({
  data: JSON.stringify({ cmd, uuid, key: "0", actionid: "test-0", ...extra }),
});
const settled = () => {
  for (let i = 0; pending.size && i < 20; i++) {
    const [id, fn] = pending.entries().next().value;
    pending.delete(id);
    fn();
  }
  assert.equal(pending.size, 0, "fixture's scheduled work did not quiesce");
};
verify(() => api.emit("run", { uuid: move }), []);
verify(() => { sockets.at(-1).open(); settled(); }, []);
assert(attempts.some((f) => f.cmd === "connected" && f.uuid === plugin));
for (const [slug, key] of Object.entries(expected)) {
  verify(() => send("run", `${plugin}.${slug}`), [key]);
}
verify(() => send("run", move, { key: "1", actionid: "test-1" }), ["M"]);
verify(() => send("run", move, { key: "2", actionid: "test-2" }), ["M"]);
for (const cmd of ["add", "keydown", "keyup"]) verify(() => send(cmd, move), []);
for (const active of [true, false]) verify(() => send("setactive", move, { active }), []);
verify(() => send("run", "com.example.other.plugin.action"), []);
verify(() => send("run", `${plugin}.unknown`), []);
verify(() => {
  sockets.at(-1).close();
  api.emit("run", { uuid: move });
  settled();
}, []);
verify(() => {
  api.connect(plugin);
  sockets.at(-1).open();
  settled();
}, []);
verify(() => send("run", move), ["M"]);
console.log(`Manifest references and packaged SDK: ${Object.keys(expected).length} mappings, inactivity, and connection cases observed.`);

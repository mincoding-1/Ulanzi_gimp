"use strict";

$UD.onRun((event) => {
  const key = gimpHotkeys.get(event?.uuid);
  if (key && $UD.websocket?.readyState === WebSocket.OPEN) {
    $UD.hotkey(key);
  }
});

$UD.connect(gimpPluginId);

<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Break & Hydration Reminder</title>
<style>
  body { font-family: Arial, sans-serif; background:#f2f4f7; display:flex;
         justify-content:center; align-items:center; min-height:100vh; margin:0; }
  .card { background:#fff; padding:30px; border-radius:14px; width:min(420px,90%);
          text-align:center; box-shadow:0 4px 16px rgba(0,0,0,.1); }
  button, a.wa { display:block; box-sizing:border-box; width:100%; padding:12px;
          margin-top:10px; border:0; border-radius:8px; color:#fff; font-size:16px;
          font-weight:bold; cursor:pointer; text-decoration:none; }
  button:disabled { opacity:.4; cursor:not-allowed; }
  #start { background:green; } #stop { background:red; } a.wa { background:#25D366; }
  .info { color:gray; text-align:left; }
  .running { color:green; } .stopped { color:red; }
</style>
</head>
<body>
<main class="card">
  <h1>🧘‍♂️ Break & Hydration Reminder</h1>
  <p id="status" class="stopped">Status: Berhenti</p>
  <p class="info">• Minum air: tiap 30 detik<br>• Istirahat: tiap 60 detik</p>
  <button id="start">Mulai Reminder</button>
  <button id="stop" disabled>Hentikan Reminder</button>
  <a class="wa" id="wa" target="_blank">Kirim Pengingat ke WhatsApp</a>
</main>

<script>
  // ===== PENGATURAN (ubah di sini) =====
  const WATER_SEC = 30;
  const BREAK_SEC = 60;
  const WA_NUMBER = "6285748249026"; // format tanpa tanda +
  const WA_TEXT   = "Halo! Waktunya bangun sejenak, peregangan, dan minum air! 💪";
  // =====================================

  const status = document.getElementById("status");
  const start = document.getElementById("start");
  const stop = document.getElementById("stop");
  document.getElementById("wa").href =
    "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(WA_TEXT);

  let t1, t2;

  function notify(title, body) {
    if (Notification.permission === "granted") new Notification(title, { body });
    else alert(title + "\n" + body);
  }

  start.onclick = async () => {
    if (Notification.permission === "default") await Notification.requestPermission();
    t1 = setInterval(() => notify("Waktunya Minum Air! 💧", "Ambil segelas air putih sekarang!"), WATER_SEC * 1000);
    t2 = setInterval(() => notify("Waktunya Istirahat! 🧘‍♂️", "Berdiri sejenak, istirahatkan mata dari layar."), BREAK_SEC * 1000);
    status.textContent = "Status: Berjalan...";
    status.className = "running";
    start.disabled = true; stop.disabled = false;
  };

  stop.onclick = () => {
    clearInterval(t1); clearInterval(t2);
    status.textContent = "Status: Berhenti";
    status.className = "stopped";
    start.disabled = false; stop.disabled = true;
  };
</script>
</body>
</html>

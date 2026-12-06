const WATER_INTERVAL = 30;  // detik
const BREAK_INTERVAL = 60;  // detik

const statusEl = document.getElementById("status");
const btnStart = document.getElementById("btnStart");
const btnStop  = document.getElementById("btnStop");
document.getElementById("w").textContent = WATER_INTERVAL;
document.getElementById("b").textContent = BREAK_INTERVAL;

let waterTimer, breakTimer;

function notify(title, body) {
  if (Notification.permission === "granted") {
    new Notification(title, { body });
  } else {
    alert(title + "\n" + body); // cadangan jika izin ditolak
  }
}

btnStart.addEventListener("click", async () => {
  if (Notification.permission === "default") {
    await Notification.requestPermission();
  }
  waterTimer = setInterval(() =>
    notify("Waktunya Minum Air! 💧", "Jaga hidrasi tubuhmu. Ambil segelas air putih!"),
    WATER_INTERVAL * 1000);

  breakTimer = setInterval(() => {
    notify("Waktunya Istirahat & Peregangan! 🧘‍♂️",
           "Berdiri sejenak, istirahatkan mata dari layar.");
    // sendWhatsApp();  // diaktifkan di Tahap 6
  }, BREAK_INTERVAL * 1000);

  statusEl.textContent = "Status: Berjalan (Running)...";
  statusEl.className = "running";
  btnStart.disabled = true;
  btnStop.disabled = false;
});

btnStop.addEventListener("click", () => {
  clearInterval(waterTimer);
  clearInterval(breakTimer);
  statusEl.textContent = "Status: Dihentikan (Stopped)";
  statusEl.className = "stopped";
  btnStart.disabled = false;
  btnStop.disabled = true;
});

body { font-family: Arial, sans-serif; background:#f2f4f7; display:flex;
       justify-content:center; align-items:center; min-height:100vh; margin:0; }
.card { background:#fff; padding:30px; border-radius:14px; width:min(420px,90%);
        text-align:center; box-shadow:0 4px 16px rgba(0,0,0,.1); }
button { width:100%; padding:12px; margin-top:10px; border:0; border-radius:8px;
         color:#fff; font-size:16px; font-weight:bold; cursor:pointer; }
button:disabled { opacity:.4; cursor:not-allowed; }
.start { background:green; } .stop { background:red; }
.info { color:gray; text-align:left; }
.running { color:green; } .stopped { color:red; }

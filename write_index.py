import os

path = r'C:\Users\USER\Downloads\Companion App\Agent\getfoodies-dashboard\v1_full\index.html'

html = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GetFoodies &mdash; Home</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
<style>
.live-clock{font-family:'JetBrains Mono',monospace;font-size:.82rem;color:var(--text2);background:var(--surface);border:1px solid var(--border);border-radius:8px;padding:.3rem .75rem}
.hero-strip{display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:.75rem;margin-bottom:1.2rem}
.hero-savings{background:linear-gradient(135deg,#001a12 0%,#003024 60%,#004a38 100%);border:1px solid rgba(168,241,64,.25);border-radius:var(--r);padding:.95rem 1.2rem;position:relative;overflow:hidden}
.hero-savings::before{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at top left,rgba(168,241,64,.12),transparent 65%);pointer-events:none}
.hs-label{font-size:.66rem;font-weight:700;text-transform:uppercase;letter-spacing:.09em;color:rgba(168,241,64,.65);margin-bottom:.25rem}
.hs-amount{font-size:1.85rem;font-weight:800;color:#A8F140;font-family:'JetBrains Mono',monospace;line-height:1;letter-spacing:-.02em}
.hs-sub{font-size:.7rem;color:rgba(255,255,255,.4);margin-top:.3rem}
.hs-badge{position:absolute;top:.8rem;right:.8rem;background:rgba(168,241,64,.12);border:1px solid rgba(168,241,64,.2);border-radius:6px;padding:.18rem .55rem;font-size:.68rem;color:#A8F140;font-weight:600}
.hs-link{display:inline-block;margin-top:.35rem;font-size:.68rem;color:rgba(168,241,64,.5);cursor:pointer;text-decoration:underline dotted}
.hs-link:hover{color:#A8F140}
.hero-kpi{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:.85rem 1rem;display:flex;flex-direction:column;gap:.4rem;transition:border-color .2s}
.hero-kpi:hover{border-color:rgba(168,241,64,.3)}
.hk-label{font-size:.66rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--text3)}
.hk-val{font-size:1.3rem;font-weight:800;line-height:1}
.hk-val.neon{color:var(--neon)}
.hk-row{display:flex;align-items:center;gap:.45rem}
.hk-trend{font-size:.66rem;font-weight:700;padding:.1rem .38rem;border-radius:4px;white-space:nowrap}
.hk-trend.up{background:rgba(168,241,64,.12);color:#A8F140}
.hk-trend.dn{background:rgba(255,82,82,.12);color:#ff5252}
.section-label{display:flex;align-items:center;gap:.5rem;font-size:.66rem;font-weight:700;text-transform:uppercase;letter-spacing:.1em;color:var(--text3);margin-bottom:.55rem}
.live-dot{width:7px;height:7px;background:#ff5252;border-radius:50%;box-shadow:0 0 0 0 rgba(255,82,82,.5);animation:pr 1.4s ease infinite;display:inline-block}
@keyframes pr{0%,100%{box-shadow:0 0 0 0 rgba(255,82,82,.4)}50%{box-shadow:0 0 0 5px rgba(255,82,82,0)}}
.neon-dot{width:7px;height:7px;background:#A8F140;border-radius:50%;animation:pn 2s ease infinite;display:inline-block}
@keyframes pn{0%,100%{box-shadow:0 0 0 0 rgba(168,241,64,.35)}50%{box-shadow:0 0 0 4px rgba(168,241,64,0)}}
.ops-belt{display:grid;grid-template-columns:1.15fr 1.2fr .9fr;gap:.85rem;margin-bottom:1.2rem}
.ops-card{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:.95rem 1rem}
.belt-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:.75rem;padding-bottom:.6rem;border-bottom:1px solid var(--border)}
.belt-title{font-weight:700;font-size:.88rem;display:flex;align-items:center;gap:.45rem}
.belt-alerts{display:flex;flex-direction:column;gap:.45rem}
.av{display:flex;gap:.6rem;padding:.6rem .75rem;border-radius:8px;border:1px solid transparent;position:relative;overflow:hidden;transition:transform .15s}
.av:hover{transform:translateX(3px)}
.av::before{content:'';position:absolute;left:0;top:0;bottom:0;width:3px;border-radius:3px 0 0 3px}
.av.cr{background:rgba(255,82,82,.05);border-color:rgba(255,82,82,.14)}.av.cr::before{background:#ff5252}
.av.wn{background:rgba(255,183,77,.05);border-color:rgba(255,183,77,.14)}.av.wn::before{background:#ffb74d}
.av.in{background:rgba(100,181,246,.05);border-color:rgba(100,181,246,.14)}.av.in::before{background:#64b5f6}
.av.gd{background:rgba(168,241,64,.05);border-color:rgba(168,241,64,.14)}.av.gd::before{background:#A8F140}
.av-ico{font-size:1.05rem;flex-shrink:0;margin-top:.05rem}
.av-body{flex:1;min-width:0}
.av-title{font-weight:700;font-size:.8rem;margin-bottom:.08rem}
.av-sub{font-size:.7rem;color:var(--text2);margin-bottom:.38rem;line-height:1.35}
.av-btn{font-size:.7rem;font-weight:600;padding:.18rem .55rem;border-radius:5px;border:none;cursor:pointer}
.av-btn.cr{background:rgba(255,82,82,.18);color:#ff5252}
.av-btn.wn{background:rgba(255,183,77,.18);color:#ffb74d}
.av-btn.in{background:rgba(100,181,246,.18);color:#64b5f6}
.av-btn.gd{background:rgba(168,241,64,.18);color:#A8F140}
.lq{background:var(--bg);border:1px solid var(--border);border-radius:8px;padding:.6rem .75rem;margin-bottom:.4rem;transition:border-color .15s}
.lq:last-of-type{margin-bottom:0}
.lq:hover{border-color:var(--text3)}
.lq.new-order{border-color:rgba(255,82,82,.4);animation:glow-red 2s ease infinite}
@keyframes glow-red{0%,100%{box-shadow:none}50%{box-shadow:0 0 12px rgba(255,82,82,.1)}}
.lq-top{display:flex;justify-content:space-between;align-items:center;margin-bottom:.25rem}
.lq-id{font-family:'JetBrains Mono',monospace;font-size:.73rem;font-weight:700;color:var(--text2)}
.lq-t{font-family:'JetBrains Mono',monospace;font-size:.82rem;font-weight:700}
.lq-t.r{color:#ff5252}.lq-t.a{color:#ffb74d}.lq-t.g{color:#A8F140}
.lq-cust{font-weight:600;font-size:.8rem;display:flex;align-items:center;gap:.3rem;margin-bottom:.12rem}
.lq-items{font-size:.72rem;color:var(--text2);margin-bottom:.4rem}
.lq-act{display:flex;gap:.4rem}
.stats-grid{display:grid;grid-template-columns:1fr 1fr;gap:.5rem;margin-bottom:.75rem}
.stat-cell{background:var(--bg);border:1px solid var(--border);border-radius:8px;padding:.6rem .75rem}
.stat-label{font-size:.65rem;font-weight:600;text-transform:uppercase;letter-spacing:.05em;color:var(--text3);margin-bottom:.2rem}
.stat-val{font-size:1.05rem;font-weight:800;line-height:1}
.stat-val.ok{color:#A8F140}.stat-val.warn{color:#ffb74d}.stat-val.bad{color:#ff5252}
.stat-sub{font-size:.65rem;color:var(--text3);margin-top:.12rem}
.retention-row{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:.85rem;margin-bottom:1.2rem}
.ret-card{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:.95rem 1rem}
.ret-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:.75rem;padding-bottom:.55rem;border-bottom:1px solid var(--border)}
.ret-title{font-weight:700;font-size:.85rem}
.seg-bar{display:flex;gap:3px;height:8px;border-radius:999px;overflow:hidden;margin:.5rem 0}
.seg-bar>div:first-child{border-radius:999px 0 0 999px}
.seg-bar>div:last-child{border-radius:0 999px 999px 0}
.seg-mini-stats{display:grid;grid-template-columns:1fr 1fr;gap:.4rem;border-top:1px dashed var(--border);padding-top:.55rem;margin-top:.35rem}
.sms-label{font-size:.65rem;color:var(--text3);margin-bottom:.12rem}
.sms-val{font-size:.88rem;font-weight:700}
.tc-row{display:flex;align-items:center;gap:.55rem;padding:.4rem .55rem;border-radius:8px;background:var(--bg);border:1px solid var(--border);margin-bottom:.35rem;transition:background .15s}
.tc-row:hover{background:var(--surface)}
.tc-rank{width:20px;height:20px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:.62rem;font-weight:800;background:rgba(168,241,64,.12);color:var(--neon);flex-shrink:0}
.tc-info{flex:1;min-width:0}
.tc-name{font-weight:600;font-size:.78rem}
.tc-meta{font-size:.65rem;color:var(--text2)}
.churn-body{font-size:.76rem;color:var(--text2);line-height:1.5;margin-bottom:.55rem}
.churn-metric{display:flex;justify-content:space-between;align-items:center;padding:.38rem 0;border-bottom:1px solid var(--border);font-size:.78rem}
.churn-metric:last-of-type{border-bottom:none}
.rev-grid{display:grid;grid-template-columns:1fr 1fr;gap:.4rem;margin-top:.6rem;border-top:1px dashed var(--border);padding-top:.6rem}
.rv-label{font-size:.65rem;color:var(--text3);margin-bottom:.12rem}
.rv-val{font-size:.85rem;font-weight:700}
.growth-row{display:grid;grid-template-columns:1fr 1fr;gap:.85rem}
.growth-card{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:.95rem 1rem}
.fn-row{margin-bottom:.42rem}
.fn-label{display:flex;justify-content:space-between;font-size:.74rem;margin-bottom:.22rem}
.fn-bar{height:5px;background:var(--border);border-radius:999px;overflow:hidden}
.fn-fill{height:100%;border-radius:999px}
</style>
</head>
<body>
<div class="app">
  <aside class="sidebar" id="sidebar"></aside>
  <main class="main">
    <header class="topbar">
      <div class="store-pill">&#128205; Mario's Pizzeria <span class="dot">&#9660;</span></div>
      <div class="topbar-right">
        <div class="live-clock" id="live-clock">--:--:--</div>
        <select class="date-pill" id="period-select" onchange="refreshKPIs()">
          <option value="today">Today</option>
          <option value="7d" selected>Last 7 Days</option>
          <option value="30d">Last 30 Days</option>
          <option value="90d">Last 90 Days</option>
        </select>
        <button class="notif-btn">&#128276;<span class="badge">3</span></button>
        <div class="avatar">MP</div>
      </div>
    </header>
    <div class="page-body">
      <div class="flex-between mb-2" style="align-items:flex-end">
        <div>
          <div class="muted" style="font-size:.68rem;text-transform:uppercase;letter-spacing:.08em;margin-bottom:.18rem">Overview</div>
          <h1 class="page-title" style="margin-bottom:0">Dashboard</h1>
        </div>
        <div class="flex-gap">
          <a href="orders.html" class="btn btn-danger btn-sm" style="font-size:.76rem">&#9889; 3 Urgent Alerts</a>
          <button class="btn btn-secondary btn-sm">&#128228; Export</button>
        </div>
      </div>

      <!-- HERO STRIP -->
      <div class="hero-strip">
        <div class="hero-savings">
          <div class="hs-badge">&#9650; &#8364;2,340 this month</div>
          <div class="hs-label">&#128176; Lifetime Commission Saved</div>
          <div class="hs-amount" id="savings-value">&#8364;14,847</div>
          <div class="hs-sub">vs 30% Uber Eats / Deliveroo commission</div>
          <span class="hs-link" onclick="openModal('rate-modal')">Change platform &#9660;</span>
        </div>
        <div class="hero-kpi">
          <div class="hk-label">Net Revenue</div>
          <div class="hk-val neon" id="kpi-rev">&#8364;9,240</div>
          <div class="hk-row">
            <canvas id="spark-rev" width="68" height="26" class="sparkline-canvas" style="width:68px;height:26px"></canvas>
            <span class="hk-trend up" id="rev-trend">&#9650; 8.4%</span>
          </div>
        </div>
        <div class="hero-kpi">
          <div class="hk-label">Total Orders</div>
          <div class="hk-val" id="kpi-orders">312</div>
          <div class="hk-row">
            <canvas id="spark-ord" width="68" height="26" class="sparkline-canvas" style="width:68px;height:26px"></canvas>
            <span class="hk-trend up" id="ord-trend">&#9650; 5.2%</span>
          </div>
        </div>
        <div class="hero-kpi">
          <div class="hk-label">Avg Order Value</div>
          <div class="hk-val">&#8364;29.61</div>
          <div class="hk-row">
            <canvas id="spark-aov" width="68" height="26" class="sparkline-canvas" style="width:68px;height:26px"></canvas>
            <span class="hk-trend up">&#9650; 3.1%</span>
          </div>
        </div>
      </div>

      <!-- LIVE OPS BELT -->
      <div class="section-label"><span class="live-dot"></span> Live Operations <span class="muted" style="font-weight:400;font-size:.66rem;text-transform:none">Real-time</span></div>
      <div class="ops-belt">
        <div class="ops-card">
          <div class="belt-header">
            <div class="belt-title">Action Centre</div>
            <span class="badge badge-red" style="font-size:.66rem">3 Urgent</span>
          </div>
          <div class="belt-alerts">
            <div class="av cr"><div class="av-ico">&#128680;</div><div class="av-body"><div class="av-title">3 orders waiting &gt;15 min</div><div class="av-sub">Kitchen queue backing up</div><button class="av-btn cr" onclick="location.href='orders.html'">Go to Live Ops &#8594;</button></div></div>
            <div class="av wn"><div class="av-ico">&#9888;&#65039;</div><div class="av-body"><div class="av-title">Low stock: Truffle Oil (2 left)</div><div class="av-sub">Still visible on customer app</div><button class="av-btn wn" onclick="location.href='menu.html'">86 in Menu &#8594;</button></div></div>
            <div class="av in"><div class="av-ico">&#128227;</div><div class="av-body"><div class="av-title">"Welcome10" &#8212; 23 uses &#183; ROI 340%</div><div class="av-sub">Revenue: &#8364;680 today</div><button class="av-btn in" onclick="location.href='marketing.html'">View Campaign &#8594;</button></div></div>
            <div class="av gd"><div class="av-ico">&#11088;</div><div class="av-body"><div class="av-title">Emma Walsh &#8212; 6 orders this week</div><div class="av-sub">Top customer &#8212; send a reward?</div><button class="av-btn gd" onclick="location.href='marketing.html'">Reward &#8594;</button></div></div>
          </div>
        </div>

        <div class="ops-card">
          <div class="belt-header">
            <div class="belt-title"><span class="live-dot"></span> Live Queue</div>
            <span class="muted" style="font-size:.7rem">48 today &#183; <span class="text-neon">&#9650; 12.4%</span></span>
          </div>
          <div class="lq new-order">
            <div class="lq-top"><span class="lq-id">#1042</span><span class="lq-t r" id="t1042">16:22</span></div>
            <div class="lq-cust">Maria Gomez <span class="badge badge-red" style="font-size:.6rem">Delivery</span></div>
            <div class="lq-items">1x Spicy Salami Pizza, 2x Garlic Bread &#183; &#8364;28.80</div>
            <div class="lq-act"><button class="btn btn-primary btn-sm" onclick="acceptOrder('1042',this)">&#10003; Accept</button><button class="btn btn-danger btn-sm">&#10007; Decline</button></div>
          </div>
          <div class="lq">
            <div class="lq-top"><span class="lq-id">#1041</span><span class="lq-t a" id="t1041">08:05</span></div>
            <div class="lq-cust">Sarah Smith <span class="badge badge-amber" style="font-size:.6rem">Pickup</span></div>
            <div class="lq-items">2x Classic Margherita &#183; &#8364;24.00</div>
          </div>
          <div class="lq">
            <div class="lq-top"><span class="lq-id">#1040</span><span class="lq-t g">02:10</span></div>
            <div class="lq-cust">John Doe <span class="badge badge-green" style="font-size:.6rem">Ready</span></div>
            <div class="lq-items">1x Vegan Bowl &#183; &#8364;13.50</div>
          </div>
          <a href="orders.html" class="btn btn-secondary fullw mt-2" style="justify-content:center;font-size:.78rem">View All Orders &#8594;</a>
        </div>

        <div class="ops-card">
          <div class="belt-header">
            <div class="belt-title">Today at a Glance</div>
            <span class="badge badge-green" style="font-size:.66rem">&#9679; Live</span>
          </div>
          <div class="stats-grid">
            <div class="stat-cell"><div class="stat-label">Orders</div><div class="stat-val ok">48</div><div class="stat-sub">&#9650; 12.4% vs Mon</div></div>
            <div class="stat-cell"><div class="stat-label">Avg Wait</div><div class="stat-val warn">14 min</div><div class="stat-sub">&#9888; target &lt;12m</div></div>
            <div class="stat-cell"><div class="stat-label">Delivered</div><div class="stat-val ok">34</div><div class="stat-sub">97.1% success</div></div>
            <div class="stat-cell"><div class="stat-label">Revenue</div><div class="stat-val ok">&#8364;1,245</div><div class="stat-sub">&#8364;29.6 AOV</div></div>
            <div class="stat-cell"><div class="stat-label">Queue Now</div><div class="stat-val bad">3</div><div class="stat-sub">awaiting accept</div></div>
            <div class="stat-cell"><div class="stat-label">Drivers On</div><div class="stat-val">2/3</div><div class="stat-sub">1 available</div></div>
          </div>
          <div style="font-size:.65rem;color:var(--text3);font-weight:600;margin-bottom:.35rem">ORDERS / HOUR</div>
          <div style="height:50px"><canvas id="hourlyMini"></canvas></div>
        </div>
      </div>

      <!-- RETENTION ROW (4 horizontal cards) -->
      <div class="section-label"><span class="neon-dot"></span> Retention Engine &amp; Growth</div>
      <div class="retention-row">
        <div class="ret-card">
          <div class="ret-header"><div class="ret-title">Segments</div><span class="muted" style="font-size:.7rem">7 Days</span></div>
          <div class="seg-bar">
            <div style="width:6%;background:#A8F140"></div>
            <div style="width:27%;background:rgba(168,241,64,.35)"></div>
            <div style="width:50%;background:rgba(100,181,246,.45)"></div>
            <div style="width:13%;background:rgba(255,183,77,.55)"></div>
            <div style="width:4%;background:rgba(255,82,82,.6)"></div>
          </div>
          <div style="display:flex;flex-direction:column;gap:.25rem;font-size:.7rem;margin-bottom:.65rem">
            <div class="flex-between"><span style="color:#A8F140">&#9679; Whales</span><strong>94</strong></div>
            <div class="flex-between"><span style="color:rgba(168,241,64,.65)">&#9679; New</span><strong>87</strong></div>
            <div class="flex-between"><span style="color:#64b5f6">&#9679; Returning</span><strong>225</strong></div>
            <div class="flex-between"><span style="color:#ffb74d">&#9679; Slipping</span><strong>40</strong></div>
            <div class="flex-between"><span style="color:#ff5252">&#9679; Risk</span><strong>12</strong></div>
          </div>
          <div class="seg-mini-stats">
            <div><div class="sms-label">Repeat Rate</div><div class="sms-val text-neon">72.1%</div></div>
            <div><div class="sms-label">Avg LTV</div><div class="sms-val">&#8364;142</div></div>
            <div><div class="sms-label">Days Between</div><div class="sms-val">11.4d</div></div>
            <div><div class="sms-label">New This Week</div><div class="sms-val" style="color:var(--info)">+87</div></div>
          </div>
          <a href="customers.html" class="btn btn-secondary fullw mt-2" style="justify-content:center;font-size:.76rem">View CRM &#8594;</a>
        </div>

        <div class="ret-card">
          <div class="ret-header"><div class="ret-title">Top Customers</div><span class="muted" style="font-size:.7rem">This Week</span></div>
          <div class="tc-row"><div class="tc-rank">1</div><div class="tc-info"><div class="tc-name">&#128081; Emma Walsh</div><div class="tc-meta">6 orders &#183; LTV &#8364;890 &#183; Gold</div></div><button class="btn btn-primary btn-sm" style="font-size:.72rem" onclick="location.href='marketing.html'">Reward</button></div>
          <div class="tc-row"><div class="tc-rank">2</div><div class="tc-info"><div class="tc-name">&#128293; James O'Brien</div><div class="tc-meta">5 orders &#183; LTV &#8364;720 &#183; Gold</div></div><button class="btn btn-primary btn-sm" style="font-size:.72rem" onclick="location.href='marketing.html'">Reward</button></div>
          <div class="tc-row"><div class="tc-rank">3</div><div class="tc-info"><div class="tc-name">&#11088; Arjun Patel</div><div class="tc-meta">4 orders &#183; LTV &#8364;640 &#183; Silver</div></div><button class="btn btn-primary btn-sm" style="font-size:.72rem" onclick="location.href='marketing.html'">Reward</button></div>
          <div class="tc-row" style="opacity:.6"><div class="tc-rank">4</div><div class="tc-info"><div class="tc-name">&#128522; Daragh Kelly</div><div class="tc-meta">3 orders &#183; LTV &#8364;330 &#183; Silver</div></div><button class="btn btn-secondary btn-sm" style="font-size:.72rem">View</button></div>
          <a href="customers.html" class="btn btn-secondary fullw mt-2" style="justify-content:center;font-size:.76rem">All Customers &#8594;</a>
        </div>

        <div class="ret-card" style="border-color:rgba(255,82,82,.18);background:rgba(255,82,82,.02)">
          <div class="ret-header"><div class="ret-title" style="color:#ff8080">&#128680; Churn Risk</div><span class="badge badge-red" style="font-size:.66rem">12 at risk</span></div>
          <div class="churn-body">12 customers haven't ordered in 90+ days. Win-back with 15% off has 31% historical success rate.</div>
          <div class="churn-metric"><span class="muted" style="font-size:.75rem">At-risk LTV</span><strong class="text-danger">&#8364;2,840</strong></div>
          <div class="churn-metric"><span class="muted" style="font-size:.75rem">Avg days since order</span><strong>104d</strong></div>
          <div class="churn-metric"><span class="muted" style="font-size:.75rem">Win-back success rate</span><strong class="text-neon">31%</strong></div>
          <div class="churn-metric"><span class="muted" style="font-size:.75rem">Promo cost to recover</span><strong>&#8776; &#8364;142</strong></div>
          <div class="flex-gap mt-2"><button class="btn btn-danger" style="flex:1;font-size:.76rem" onclick="location.href='customers.html'">View At-Risk &#8594;</button><button class="btn btn-secondary btn-sm" onclick="location.href='marketing.html'">Campaign</button></div>
        </div>

        <div class="ret-card">
          <div class="ret-header"><div class="ret-title">Revenue Channels</div><span class="muted" style="font-size:.7rem">7 Days</span></div>
          <div class="chart-legend" style="margin-bottom:.4rem">
            <div class="legend-item"><div class="legend-dot" style="background:var(--neon)"></div>App</div>
            <div class="legend-item"><div class="legend-dot" style="background:var(--info)"></div>Web</div>
            <div class="legend-item"><div class="legend-dot" style="background:var(--warning)"></div>Promo</div>
          </div>
          <div style="height:130px"><canvas id="channelChart"></canvas></div>
          <div class="rev-grid">
            <div><div class="rv-label">Top Day</div><div class="rv-val">Saturday</div></div>
            <div><div class="rv-label">Peak Hour</div><div class="rv-val">7&#8211;8 PM</div></div>
            <div><div class="rv-label">App Share</div><div class="rv-val text-neon">58%</div></div>
            <div><div class="rv-label">Promo Impact</div><div class="rv-val" style="color:var(--warning)">+&#8364;960</div></div>
          </div>
        </div>
      </div>

      <!-- GROWTH BOTTOM -->
      <div class="section-label"><span class="neon-dot"></span> Growth Metrics</div>
      <div class="growth-row">
        <div class="growth-card">
          <div class="card-title" style="margin-bottom:.75rem">App Conversion Funnel</div>
          <div class="fn-row"><div class="fn-label"><span class="muted">Visits</span><strong>1,530</strong></div><div class="fn-bar"><div class="fn-fill" style="width:100%;background:var(--border)"></div></div></div>
          <div class="fn-row"><div class="fn-label"><span class="muted">Added to Cart</span><strong>612 (40%)</strong></div><div class="fn-bar"><div class="fn-fill" style="width:40%;background:var(--info)"></div></div></div>
          <div class="fn-row"><div class="fn-label"><span class="muted">Checked Out</span><strong>380 (24.8%)</strong></div><div class="fn-bar"><div class="fn-fill" style="width:25%;background:var(--warning)"></div></div></div>
          <div class="fn-row"><div class="fn-label"><span class="muted">Orders Placed</span><strong class="text-neon">312 (20.4%)</strong></div><div class="fn-bar"><div class="fn-fill" style="width:20%;background:var(--neon)"></div></div></div>
        </div>
        <div class="growth-card">
          <div class="card-title" style="margin-bottom:.75rem">Active Drivers</div>
          <div style="display:flex;flex-direction:column;gap:.4rem">
            <div style="display:flex;align-items:center;gap:.65rem;padding:.5rem .65rem;background:var(--bg);border:1px solid var(--border);border-radius:8px"><div style="width:32px;height:32px;border-radius:50%;background:rgba(168,241,64,.12);display:flex;align-items:center;justify-content:center;font-size:.95rem">&#128693;</div><div style="flex:1"><div style="font-weight:600;font-size:.82rem">Carlos M.</div><div style="font-size:.68rem" class="delivering">&#9679; Delivering &#8212; ETA 8 min</div></div><span class="badge badge-green">1 order</span></div>
            <div style="display:flex;align-items:center;gap:.65rem;padding:.5rem .65rem;background:var(--bg);border:1px solid var(--border);border-radius:8px"><div style="width:32px;height:32px;border-radius:50%;background:rgba(255,183,77,.12);display:flex;align-items:center;justify-content:center;font-size:.95rem">&#128663;</div><div style="flex:1"><div style="font-weight:600;font-size:.82rem">Anna P.</div><div style="font-size:.68rem;color:var(--warning)">&#9679; Returning</div></div><span class="badge badge-amber">0 orders</span></div>
            <div style="display:flex;align-items:center;gap:.65rem;padding:.5rem .65rem;background:var(--bg);border:1px solid var(--border);border-radius:8px"><div style="width:32px;height:32px;border-radius:50%;background:rgba(100,181,246,.12);display:flex;align-items:center;justify-content:center;font-size:.95rem">&#127949;&#65039;</div><div style="flex:1"><div style="font-weight:600;font-size:.82rem">Rahul K.</div><div style="font-size:.68rem;color:var(--info)">&#9679; Available</div></div><span class="badge badge-blue">Ready</span></div>
          </div>
          <a href="orders.html#drivers" class="btn btn-secondary fullw mt-2" style="justify-content:center;font-size:.78rem">Full Driver Management &#8594;</a>
        </div>
      </div>
    </div>
  </main>
</div>

<div class="modal-overlay" id="rate-modal">
  <div class="modal">
    <div class="modal-header"><div class="modal-title">&#128202; Change Comparison Rate</div><button class="modal-close" onclick="closeModal('rate-modal')">&#10005;</button></div>
    <p class="muted mb-2" style="font-size:.88rem">Choose which platform rate to compare savings against.</p>
    <div class="form-group"><label class="form-label">Platform</label><select class="form-select" id="rate-platform" onchange="updateRate()"><option>Uber Eats (30%)</option><option selected>Deliveroo (25%)</option><option>JustEat (20%)</option><option>Custom rate</option></select></div>
    <div class="form-group" id="custom-rate-row" style="display:none"><label class="form-label">Custom Rate (%)</label><input type="number" class="form-input" placeholder="e.g. 28"></div>
    <div class="flex-gap" style="justify-content:flex-end;gap:.75rem;margin-top:1rem"><button class="btn btn-secondary" onclick="closeModal('rate-modal')">Cancel</button><button class="btn btn-primary" onclick="closeModal('rate-modal')">Apply</button></div>
  </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
<script src="nav.js"></script>
<script>
initNav('home');
function tick(){var n=new Date(),h=String(n.getHours()).padStart(2,'0'),m=String(n.getMinutes()).padStart(2,'0'),s=String(n.getSeconds()).padStart(2,'0');var el=document.getElementById('live-clock');if(el)el.textContent=h+':'+m+':'+s;}
tick();setInterval(tick,1000);
function spark(id,data,color){new Chart(document.getElementById(id),{type:'line',data:{labels:data.map(function(_,i){return i;}),datasets:[{data:data,borderColor:color,borderWidth:1.5,tension:.4,pointRadius:0,fill:false}]},options:{responsive:false,scales:{x:{display:false},y:{display:false}},plugins:{legend:{display:false},tooltip:{enabled:false}}}});}
spark('spark-rev',[5200,6100,5800,7200,7900,8400,9240],'#A8F140');
spark('spark-ord',[210,240,225,280,295,305,312],'#A8F140');
spark('spark-aov',[27,28,27.5,29,28.8,29.3,29.61],'#A8F140');
new Chart(document.getElementById('hourlyMini'),{type:'bar',data:{labels:['12','1','2','3','4','5','6','7','8','9','10','11','12','1','2'],datasets:[{data:[3,8,15,18,12,9,14,22,35,42,38,28,19,12,6],backgroundColor:function(d){return d.dataIndex>=12?'rgba(168,241,64,.9)':'rgba(168,241,64,.3)';},borderRadius:2}]},options:{responsive:true,maintainAspectRatio:false,scales:{x:{display:false},y:{display:false}},plugins:{legend:{display:false},tooltip:{enabled:false}}}});
new Chart(document.getElementById('channelChart'),{type:'bar',data:{labels:['M','T','W','T','F','S','S'],datasets:[{label:'App',data:[480,620,590,700,980,1100,980],backgroundColor:'rgba(168,241,64,.75)',borderRadius:2,stack:'s'},{label:'Web',data:[180,220,200,260,420,480,390],backgroundColor:'rgba(100,181,246,.65)',borderRadius:2,stack:'s'},{label:'Promo',data:[80,150,110,130,220,280,200],backgroundColor:'rgba(255,183,77,.6)',borderRadius:2,stack:'s'}]},options:{responsive:true,maintainAspectRatio:false,scales:{x:{grid:{display:false},ticks:{color:'#6b6b80',font:{size:9}}},y:{grid:{color:'rgba(42,42,62,.8)'},ticks:{display:false},border:{display:false},stacked:true}},plugins:{legend:{display:false}}}});
var t1042=982,t1041=485;
setInterval(function(){t1042++;t1041++;var f=function(s){return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');};var e1=document.getElementById('t1042');if(e1){e1.textContent=f(t1042);e1.className='lq-t '+(t1042>900?'r':t1042>600?'a':'g');}var e2=document.getElementById('t1041');if(e2){e2.textContent=f(t1041);e2.className='lq-t '+(t1041>900?'r':t1041>600?'a':'g');}},1000);
function refreshKPIs(){var p=document.getElementById('period-select').value;var d={today:{rev:'\u20ac1,245',orders:'48',revT:'\u25b2 12.4%',ordT:'\u25b2 5.2%'},'7d':{rev:'\u20ac9,240',orders:'312',revT:'\u25b2 8.4%',ordT:'\u25b2 5.2%'},'30d':{rev:'\u20ac38,450',orders:'1,248',revT:'\u25b2 9.1%',ordT:'\u25b2 7.3%'},'90d':{rev:'\u20ac112,800',orders:'3,640',revT:'\u25b2 14.2%',ordT:'\u25b2 11.5%'}};var r=d[p]||d['7d'];document.getElementById('kpi-rev').textContent=r.rev;document.getElementById('kpi-orders').textContent=r.orders;document.getElementById('rev-trend').textContent=r.revT;document.getElementById('ord-trend').textContent=r.ordT;}
(function(){var target=14847,cur=12000;var el=document.getElementById('savings-value');var step=function(){cur=Math.min(cur+160,target);el.textContent='\u20ac'+cur.toLocaleString();if(cur<target)requestAnimationFrame(step);};requestAnimationFrame(step);})();
function acceptOrder(id,btn){var c=btn.closest('.lq');c.style.transition='all .3s';c.style.opacity='0';c.style.transform='translateX(20px)';setTimeout(function(){c.remove();},300);}
function openModal(id){document.getElementById(id).classList.add('open');}
function closeModal(id){document.getElementById(id).classList.remove('open');}
function updateRate(){document.getElementById('custom-rate-row').style.display=document.getElementById('rate-platform').value.includes('Custom')?'block':'none';}
</script>
</body>
</html>'''

with open(path, 'w', encoding='utf-8') as f:
    f.write(html)

size = os.path.getsize(path)
print(f"Written successfully. Size: {size} bytes")

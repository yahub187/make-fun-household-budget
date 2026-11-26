#!/usr/bin/env python3
"""AnggaranKeluarga - pembangun situs perencana anggaran rumah tangga.

Menulis app/index.html (satu file mandiri, berjalan luring dari berkasnya
sendiri di desktop maupun ponsel) dan dossier.json yang deterministik:
dua kali jalan menghasilkan byte yang identik.
"""

import hashlib
import json
import os

SITE_TITLE = "AnggaranKeluarga"
SITE_TAGLINE = "Perencana Anggaran Rumah Tangga Indonesia"
INDEX_FILENAME = "index.html"
DOSSIER_FILENAME = "dossier.json"

HTML = r"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AnggaranKeluarga — Perencana Anggaran Rumah Tangga</title>
<style>
:root{
  --bg:#f6f4ee; --panel:#ffffff; --ink:#1d2733; --muted:#5c6a76;
  --brand:#0e7a5f; --brand2:#0a5c47; --accent:#e8a13a; --danger:#c0392b;
  --warn:#d9822b; --ok:#0e7a5f; --line:#ddd6c8; --chip:#eef6f2;
}
*{box-sizing:border-box}
body{margin:0;font-family:"Segoe UI",system-ui,-apple-system,Roboto,Arial,sans-serif;background:var(--bg);color:var(--ink);line-height:1.55}
header{background:var(--brand2);color:#fff;box-shadow:0 2px 8px rgba(0,0,0,.18)}
.wrap{max-width:1080px;margin:0 auto;padding:0 16px}
.topbar{display:flex;align-items:center;gap:14px;padding:10px 0;flex-wrap:wrap}
.logo{font-size:1.35rem;font-weight:800;letter-spacing:.2px}
.logo span{color:var(--accent)}
nav{display:flex;gap:4px;flex-wrap:wrap;margin-left:auto}
nav a{color:#dff2ea;text-decoration:none;padding:7px 11px;border-radius:8px;font-size:.93rem}
nav a:hover{background:rgba(255,255,255,.14);color:#fff}
nav a.aktif{background:var(--accent);color:#231a05;font-weight:700}
main{padding:26px 0 60px}
section{display:none}
section.aktif{display:block}
h1{font-size:2rem;margin:.2em 0 .35em}
h2{font-size:1.45rem;margin:.2em 0 .5em;color:var(--brand2)}
h3{margin:.4em 0 .3em}
p.lead{font-size:1.08rem;color:var(--muted);max-width:66ch}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin:18px 0}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px 18px;box-shadow:0 1px 3px rgba(30,40,30,.05)}
.card h3{margin-top:0}
.card a{color:var(--brand);font-weight:700;text-decoration:none}
.card a:hover{text-decoration:underline}
.angka{font-size:1.5rem;font-weight:800;color:var(--brand2)}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:20px;margin:16px 0;box-shadow:0 1px 3px rgba(30,40,30,.05)}
label{display:block;font-size:.9rem;font-weight:600;margin:12px 0 4px}
input[type=number],select{width:100%;padding:9px 10px;border:1px solid #b9c2b8;border-radius:9px;font-size:1rem;background:#fff}
input[type=range]{width:100%}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:22px}
@media (max-width:760px){.cols{grid-template-columns:1fr} h1{font-size:1.55rem}}
table{border-collapse:collapse;width:100%;margin:10px 0;font-size:.96rem}
th,td{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left}
th{background:var(--chip);color:var(--brand2)}
td.r,th.r{text-align:right;font-variant-numeric:tabular-nums}
.bar{height:16px;background:#eee7d6;border-radius:8px;overflow:hidden;margin:4px 0 10px}
.bar i{display:block;height:100%;background:var(--brand);width:0%}
.bar.warn i{background:var(--warn)} .bar.bad i{background:var(--danger)}
.pill{display:inline-block;padding:3px 12px;border-radius:999px;font-weight:700;font-size:.88rem;background:var(--chip);color:var(--brand2)}
.pill.warn{background:#fbeed7;color:#8a5410}.pill.bad{background:#fbe3e0;color:var(--danger)}
button{background:var(--brand);color:#fff;border:0;border-radius:9px;padding:10px 16px;font-size:.98rem;font-weight:700;cursor:pointer;margin:6px 8px 6px 0}
button:hover{background:var(--brand2)}
button.alt{background:#fff;color:var(--brand2);border:1px solid var(--brand)}
.hasil{font-size:1.06rem}
.hasil b{font-variant-numeric:tabular-nums}
.kecil{font-size:.86rem;color:var(--muted)}
footer{border-top:1px solid var(--line);padding:22px 0 34px;color:var(--muted);font-size:.9rem}
.tip{border-left:5px solid var(--accent)}
canvas{max-width:100%}
</style>
</head>
<body>
<header>
  <div class="wrap topbar">
    <div class="logo">Anggaran<span>Keluarga</span></div>
    <nav id="nav">
      <a href="#beranda" data-r="beranda">Beranda</a>
      <a href="#kalkulator" data-r="kalkulator">Kalkulator</a>
      <a href="#rencana" data-r="rencana">Rencana 50/30/20</a>
      <a href="#darurat" data-r="darurat">Dana Darurat</a>
      <a href="#simulasi" data-r="simulasi">Simulasi Tabungan</a>
      <a href="#acuan" data-r="acuan">Angka Acuan</a>
      <a href="#tips" data-r="tips">Tips</a>
      <a href="#sumber" data-r="sumber">Sumber</a>
    </nav>
  </div>
</header>
<main class="wrap">

<section id="beranda">
  <h1>Atur uang keluarga tanpa spreadsheet.</h1>
  <p class="lead">AnggaranKeluarga membantu keluarga Indonesia merencanakan pengeluaran bulanan:
  hitung anggaran nyata Anda, bagi pendapatan dengan kaidah 50/30/20, siapkan dana darurat,
  dan simulasikan target tabungan — semua di halaman ini, tanpa koneksi internet dan tanpa akun.</p>
  <div class="grid">
    <div class="card"><div class="angka">Rp5.396.761</div><h3>UMP DKI Jakarta 2025</h3>
      <p>Upah minimum provinsi tertinggi di Indonesia, acuan umum gaji awal keluarga muda di ibu kota.</p>
      <p class="kecil">Sumber: Pemprov DKI Jakarta, 2025.</p></div>
    <div class="card"><div class="angka">1,57%</div><h3>Inflasi Indonesia 2024</h3>
      <p>Kenaikan harga tahun kalender 2024. Anggaran yang baik menaikkan pos belanja sekitar angka ini tiap tahun.</p>
      <p class="kecil">Sumber: Badan Pusat Statistik (BPS), 2025.</p></div>
    <div class="card"><div class="angka">50/30/20</div><h3>Kaidah pembagian gaji</h3>
      <p>50% kebutuhan, 30% keinginan, 20% tabungan dan utang. Titik awal yang realistis untuk sebagian besar keluarga.</p>
      <a href="#rencana">Hitung pembagian Anda →</a></div>
    <div class="card"><div class="angka">3–6×</div><h3>Dana darurat ideal</h3>
      <p>Simpanan setara 3 sampai 6 kali pengeluaran bulanan melindungi keluarga dari kehilangan pekerjaan dan biaya tak terduga.</p>
      <a href="#darurat">Hitung target Anda →</a></div>
  </div>
  <div class="panel">
    <h2>Mulai dari mana?</h2>
    <p>1. Buka <a href="#kalkulator"><b>Kalkulator Anggaran</b></a> dan isi pengeluaran keluarga Anda bulan ini.</p>
    <p>2. Bandingkan hasilnya dengan <a href="#rencana"><b>Rencana 50/30/20</b></a> untuk melihat pos mana yang melebihi jatah.</p>
    <p>3. Tetapkan target <a href="#darurat"><b>Dana Darurat</b></a>, lalu buat setoran bulanannya di <a href="#simulasi"><b>Simulasi Tabungan</b></a>.</p>
    <p class="kecil">Semua perhitungan terjadi di peramban Anda. Tidak ada data yang dikirim ke mana pun.</p>
  </div>
</section>

<section id="kalkulator">
  <h2>Kalkulator Anggaran Bulanan</h2>
  <p class="lead">Isi pendapatan dan pengeluaran keluarga Anda. Hasil diperbarui langsung saat Anda mengetik.</p>
  <div class="cols">
    <div class="panel">
      <label for="k-pendapatan">Pendapatan keluarga per bulan (Rp)</label>
      <input type="number" id="k-pendapatan" value="7500000" min="0" step="50000">
      <label for="k-anggota">Jumlah anggota keluarga</label>
      <input type="number" id="k-anggota" value="4" min="1" max="20" step="1">
      <h3>Pengeluaran per bulan (Rp)</h3>
      <div id="k-pos"></div>
      <button id="k-contoh" type="button">Isi contoh keluarga</button>
      <button id="k-reset" type="button" class="alt">Kosongkan</button>
    </div>
    <div class="panel hasil" id="k-hasil"></div>
  </div>
</section>

<section id="rencana">
  <h2>Rencana 50/30/20</h2>
  <p class="lead">Masukkan pendapatan bulanan, lalu lihat jatah rupiah untuk kebutuhan (50%), keinginan (30%),
  dan tabungan serta pelunasan utang (20%), lengkap dengan batas atas tiap pos.</p>
  <div class="cols">
    <div class="panel">
      <label for="r-pendapatan">Pendapatan per bulan (Rp)</label>
      <input type="number" id="r-pendapatan" value="7500000" min="0" step="50000">
      <input type="range" id="r-geser" min="1000000" max="30000000" step="100000" value="7500000">
      <p class="kecil">Geser untuk mencoba angka lain, atau ketik langsung.</p>
      <div id="r-ringkasan"></div>
    </div>
    <div class="panel">
      <h3>Batas atas tiap pos dari jatah kebutuhan</h3>
      <div id="r-pos"></div>
    </div>
  </div>
</section>

<section id="darurat">
  <h2>Kalkulator Dana Darurat</h2>
  <p class="lead">Dana darurat adalah simpanan terpisah untuk keadaan mendesak: kehilangan pekerjaan, sakit, atau perbaikan mendadak.
  Targetnya dihitung dari pengeluaran bulanan dan ketetapan penghasilan Anda.</p>
  <div class="cols">
    <div class="panel">
      <label for="d-pengeluaran">Pengeluaran pokok per bulan (Rp)</label>
      <input type="number" id="d-pengeluaran" value="4500000" min="0" step="50000">
      <label for="d-status">Keadaan penghasilan</label>
      <select id="d-status">
        <option value="3">Karyawan tetap, dua penghasilan — 3 bulan</option>
        <option value="6" selected>Satu penghasilan tetap — 6 bulan</option>
        <option value="9">Penghasilan tidak tetap / wiraswasta — 9 bulan</option>
        <option value="12">Wiraswasta musiman — 12 bulan</option>
      </select>
      <label for="d-saat-ini">Dana darurat saat ini (Rp)</label>
      <input type="number" id="d-saat-ini" value="3000000" min="0" step="100000">
    </div>
    <div class="panel hasil" id="d-hasil"></div>
  </div>
</section>

<section id="simulasi">
  <h2>Simulasi Tabungan Tujuan</h2>
  <p class="lead">Punya tujuan — uang muka rumah, biaya sekolah, kendaraan, liburan keluarga? Hitung setoran bulanan yang dibutuhkan.</p>
  <div class="cols">
    <div class="panel">
      <label for="s-target">Target dana (Rp)</label>
      <input type="number" id="s-target" value="50000000" min="0" step="500000">
      <label for="s-bulan">Jangka waktu (bulan)</label>
      <input type="number" id="s-bulan" value="24" min="1" max="360" step="1">
      <label for="s-bunga">Perkiraan imbal hasil per tahun (%)</label>
      <input type="number" id="s-bunga" value="4" min="0" max="30" step="0.5">
      <label for="s-awal">Tabungan awal (Rp)</label>
      <input type="number" id="s-awal" value="5000000" min="0" step="100000">
    </div>
    <div class="panel hasil" id="s-hasil"></div>
  </div>
</section>

<section id="acuan">
  <h2>Angka Acuan Indonesia</h2>
  <p class="lead">Angka resmi yang berguna sebagai pembanding saat menyusun anggaran. Selalu cantumkan sumber dan tahunnya —
  angka yang sama dari tahun berbeda tidak bisa dibandingkan begitu saja.</p>
  <div class="panel">
    <table>
      <tr><th>Angka acuan</th><th class="r">Nilai</th><th>Sumber</th></tr>
      <tr><td>UMP DKI Jakarta per bulan, 2025</td><td class="r">Rp5.396.761</td><td>Pemprov DKI Jakarta, 2025</td></tr>
      <tr><td>Inflasi tahun kalender 2024</td><td class="r">1,57%</td><td>BPS, Januari 2025</td></tr>
      <tr><td>Penduduk miskin, September 2024</td><td class="r">8,57% (24,06 juta jiwa)</td><td>BPS, 2025</td></tr>
      <tr><td>Garis kemiskinan per kapita per bulan, September 2024</td><td class="r">Rp595.242</td><td>BPS, 2025</td></tr>
      <tr><td>Iuran BPJS Kesehatan kelas III per orang per bulan (dibayar peserta)</td><td class="r">Rp35.000</td><td>BPJS Kesehatan, 2024</td></tr>
      <tr><td>Tarif listrik PLN golongan R-1 1.300 VA per kWh</td><td class="r">Rp1.444,70</td><td>PLN, tarif dasar 2024</td></tr>
    </table>
    <p class="kecil">Cara memakai tabel ini: bandingkan gaji Anda dengan UMP daerah Anda; naikkan pos belanja tahunan sekitar inflasi;
    dan pastikan pengeluaran pokok per orang jauh di atas garis kemiskinan sebelum menambah pos gaya hidup.</p>
  </div>
  <div class="panel">
    <h3>Contoh anggaran keluarga 4 orang, pendapatan Rp7.500.000</h3>
    <table>
      <tr><th>Pos</th><th class="r">Rupiah</th><th class="r">Persen</th></tr>
      <tr><td>Tempat tinggal (kontrakan/cicilan)</td><td class="r">1.800.000</td><td class="r">24%</td></tr>
      <tr><td>Makanan dan dapur</td><td class="r">1.900.000</td><td class="r">25%</td></tr>
      <tr><td>Transportasi</td><td class="r">600.000</td><td class="r">8%</td></tr>
      <tr><td>Listrik, air, pulsa, internet</td><td class="r">550.000</td><td class="r">7%</td></tr>
      <tr><td>Pendidikan anak</td><td class="r">500.000</td><td class="r">7%</td></tr>
      <tr><td>Kesehatan dan BPJS</td><td class="r">250.000</td><td class="r">3%</td></tr>
      <tr><td>Hiburan dan makan di luar</td><td class="r">400.000</td><td class="r">5%</td></tr>
      <tr><td>Tabungan dan dana darurat</td><td class="r">1.200.000</td><td class="r">16%</td></tr>
      <tr><td>Lain-lain dan cadangan</td><td class="r">300.000</td><td class="r">4%</td></tr>
      <tr><th>Total</th><th class="r">7.500.000</th><th class="r">100%</th></tr>
    </table>
  </div>
</section>

<section id="tips">
  <h2>Tips yang Terbukti di Dapur Nyata</h2>
  <div class="grid">
    <div class="card tip"><h3>Bayar diri sendiri dulu</h3><p>Pindahkan pos tabungan pada hari gajian, bukan dari sisa akhir bulan. Sisa hampir selalu habis; setoran di awal hampir selalu bertahan.</p></div>
    <div class="card tip"><h3>Satu rekening, satu tugas</h3><p>Pisahkan rekening belanja harian dari rekening tabungan. Gesekan kecil — harus transfer antar-rekening — menahan pembelian impulsif.</p></div>
    <div class="card tip"><h3>Aturan 24 jam</h3><p>Untuk pembelian non-pokok di atas Rp300.000, tunggu 24 jam. Sebagian besar keinginan hilang sendiri; yang bertahan biasanya memang dibutuhkan.</p></div>
    <div class="card tip"><h3>Belanja dengan daftar</h3><p>Daftar belanja mingguan dan perut kenyang memangkas belanja dapur 10–20%. Pasar dan toko selalu menang melawan pembeli tanpa daftar.</p></div>
    <div class="card tip"><h3>Audit langganan tiap 3 bulan</h3><p>Streaming, aplikasi, dan keanggotaan yang jarang dipakai adalah kebocoran paling sunyi. Batalkan satu saja sudah menyelamatkan ratusan ribu per tahun.</p></div>
    <div class="card tip"><h3>Amplop untuk pos liar</h3><p>Pos yang selalu jebol — biasanya makan di luar dan transportasi daring — diberi jatah tunai atau dompet digital terpisah. Habis berarti berhenti.</p></div>
    <div class="card tip"><h3>Rapat uang 15 menit</h3><p>Sekali seminggu, pasangan melihat saldo dan tagihan bersama selama 15 menit. Anggaran gagal karena tidak dilihat, bukan karena angkanya salah.</p></div>
    <div class="card tip"><h3>Naikkan setoran, bukan gaya hidup</h3><p>Saat gaji naik, naikkan setoran tabungan setidaknya separuh dari kenaikannya. Gaya hidup boleh ikut naik — separuhnya saja.</p></div>
  </div>
</section>

<section id="sumber">
  <h2>Sumber dan Cara Kerja</h2>
  <div class="panel">
    <h3>Cara kerja situs ini</h3>
    <p>Situs ini satu berkas HTML mandiri. Seluruh perhitungan — kalkulator anggaran, pembagian 50/30/20, dana darurat,
    dan simulasi tabungan — berjalan dengan JavaScript di peramban Anda. Tidak ada permintaan jaringan, tidak ada pelacak,
    dan angka yang Anda ketik tidak pernah meninggalkan perangkat Anda.</p>
    <h3>Sumber angka acuan</h3>
    <p>• Badan Pusat Statistik (BPS): inflasi 2024 sebesar 1,57%; kemiskinan September 2024 sebesar 8,57% (24,06 juta jiwa);
    garis kemiskinan September 2024 sebesar Rp595.242 per kapita per bulan.</p>
    <p>• Pemerintah Provinsi DKI Jakarta: UMP 2025 sebesar Rp5.396.761 per bulan.</p>
    <p>• BPJS Kesehatan: iuran kelas III Rp42.000 per orang per bulan, peserta membayar Rp35.000 setelah subsidi pemerintah.</p>
    <p>• PLN: tarif dasar listrik golongan R-1 1.300 VA sebesar Rp1.444,70 per kWh.</p>
    <h3>Kaidah yang dipakai</h3>
    <p>Pembagian 50/30/20 dipopulerkan oleh Elizabeth Warren dalam buku <i>All Your Worth</i> (2005).
    Target dana darurat 3–12 bulan pengeluaran mengikuti praktik perencanaan keuangan keluarga pada umumnya,
    disesuaikan dengan ketetapan penghasilan. Simulasi tabungan memakai rumus anuitas setoran bulanan
    dengan imbal hasil tahunan yang Anda masukkan — hasil simulasi adalah perkiraan, bukan janji imbal hasil.</p>
  </div>
</section>

</main>
<footer>
  <div class="wrap">AnggaranKeluarga — dibuat untuk membantu keluarga Indonesia merencanakan anggarannya.
  Angka acuan bersumber dari BPS, Pemprov DKI Jakarta, BPJS Kesehatan, dan PLN; perhitungan bersifat edukasi, bukan nasihat keuangan pribadi.</div>
</footer>

<script>
"use strict";
var POS = [
  ["tinggal","Tempat tinggal",1800000],
  ["makan","Makanan dan dapur",1900000],
  ["transport","Transportasi",600000],
  ["utilitas","Listrik, air, pulsa, internet",550000],
  ["pendidikan","Pendidikan",500000],
  ["kesehatan","Kesehatan dan BPJS",250000],
  ["hiburan","Hiburan dan gaya hidup",400000],
  ["cicilan","Cicilan dan utang",0],
  ["lainnya","Lain-lain",300000]
];
function rp(n){ if(!isFinite(n)) n=0; return "Rp"+Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,"."); }
function num(id){ var v=parseFloat(document.getElementById(id).value); return isNaN(v)?0:v; }
function rute(){
  var h=(location.hash||"#beranda").slice(1);
  var secs=document.querySelectorAll("main section");
  var ada=false;
  secs.forEach(function(s){ if(s.id===h) ada=true; });
  if(!ada) h="beranda";
  secs.forEach(function(s){ s.classList.toggle("aktif", s.id===h); });
  document.querySelectorAll("#nav a").forEach(function(a){ a.classList.toggle("aktif", a.getAttribute("data-r")===h); });
  window.scrollTo(0,0);
}
window.addEventListener("hashchange", rute);

function bangunPos(){
  var box=document.getElementById("k-pos"); box.innerHTML="";
  POS.forEach(function(p){
    var lab=document.createElement("label"); lab.textContent=p[1]; lab.setAttribute("for","pos-"+p[0]);
    var inp=document.createElement("input"); inp.type="number"; inp.id="pos-"+p[0]; inp.min="0"; inp.step="10000"; inp.value=p[2];
    inp.addEventListener("input", hitungKalkulator);
    box.appendChild(lab); box.appendChild(inp);
  });
}
function hitungKalkulator(){
  var pendapatan=num("k-pendapatan"), anggota=Math.max(1,num("k-anggota"));
  var total=0, baris="";
  POS.forEach(function(p){
    var v=num("pos-"+p[0]); total+=v;
    var pct=pendapatan>0? v/pendapatan*100:0;
    var cls=pct>35?"bad":(pct>25?"warn":"");
    baris+="<div><b>"+p[1]+"</b> — "+rp(v)+" ("+pct.toFixed(1)+"%)<div class='bar "+cls+"'><i style='width:"+Math.min(100,pct)+"%'></i></div></div>";
  });
  var sisa=pendapatan-total;
  var rasio=pendapatan>0? sisa/pendapatan*100:0;
  var status, cls;
  if(rasio>=20){ status="Sehat"; cls=""; }
  else if(rasio>=0){ status="Perhatian — tabungan di bawah 20%"; cls="warn"; }
  else { status="Kritis — pengeluaran melebihi pendapatan"; cls="bad"; }
  document.getElementById("k-hasil").innerHTML=
    "<h3>Ringkasan bulan ini</h3>"+
    "<p>Pendapatan: <b>"+rp(pendapatan)+"</b><br>Total pengeluaran: <b>"+rp(total)+"</b><br>"+
    "Sisa untuk ditabung: <b>"+rp(sisa)+"</b> ("+rasio.toFixed(1)+"% dari pendapatan)</p>"+
    "<p>Status anggaran: <span class='pill "+cls+"'>"+status+"</span></p>"+
    "<p>Pengeluaran per anggota keluarga: <b>"+rp(total/anggota)+"</b></p>"+baris+
    "<p class='kecil'>Bandingkan dengan kaidah 50/30/20 di halaman Rencana: kebutuhan idealnya tidak lebih dari 50% pendapatan.</p>";
}
document.getElementById("k-pendapatan").addEventListener("input", hitungKalkulator);
document.getElementById("k-anggota").addEventListener("input", hitungKalkulator);
document.getElementById("k-contoh").addEventListener("click", function(){
  document.getElementById("k-pendapatan").value=7500000;
  document.getElementById("k-anggota").value=4;
  POS.forEach(function(p){ document.getElementById("pos-"+p[0]).value=p[2]; });
  hitungKalkulator();
});
document.getElementById("k-reset").addEventListener("click", function(){
  POS.forEach(function(p){ document.getElementById("pos-"+p[0]).value=0; });
  hitungKalkulator();
});

function hitungRencana(){
  var p=num("r-pendapatan");
  document.getElementById("r-geser").value=Math.min(30000000, Math.max(1000000, p||0));
  var kebutuhan=p*0.5, keinginan=p*0.3, tabungan=p*0.2;
  document.getElementById("r-ringkasan").innerHTML=
    "<p class='hasil'>Kebutuhan (50%): <b>"+rp(kebutuhan)+"</b><br>Keinginan (30%): <b>"+rp(keinginan)+"</b><br>Tabungan &amp; utang (20%): <b>"+rp(tabungan)+"</b></p>"+
    "<div class='bar'><i style='width:50%'></i></div><div class='bar warn'><i style='width:30%'></i></div><div class='bar'><i style='width:20%'></i></div>";
  var rincian=[["Tempat tinggal",0.30],["Makanan dan dapur",0.28],["Transportasi",0.10],["Utilitas dan komunikasi",0.10],["Pendidikan",0.10],["Kesehatan",0.06],["Kebutuhan lain",0.06]];
  var html="<table><tr><th>Pos kebutuhan</th><th class='r'>Batas atas</th></tr>";
  rincian.forEach(function(r){ html+="<tr><td>"+r[0]+"</td><td class='r'>"+rp(kebutuhan*r[1])+"</td></tr>"; });
  html+="</table><p class='kecil'>Batas dihitung dari jatah kebutuhan 50%. Bila tempat tinggal saja sudah melewati 30% pendapatan, tekan pos keinginan lebih dulu sebelum memotong tabungan.</p>";
  document.getElementById("r-pos").innerHTML=html;
}
document.getElementById("r-pendapatan").addEventListener("input", hitungRencana);
document.getElementById("r-geser").addEventListener("input", function(){
  document.getElementById("r-pendapatan").value=this.value; hitungRencana();
});

function hitungDarurat(){
  var pengeluaran=num("d-pengeluaran"), bulan=num("d-status"), kini=num("d-saat-ini");
  var target=pengeluaran*bulan, kurang=Math.max(0,target-kini);
  var persen=target>0? Math.min(100, kini/target*100):100;
  document.getElementById("d-hasil").innerHTML=
    "<h3>Target dana darurat Anda</h3>"+
    "<p>Target ("+bulan+" × "+rp(pengeluaran)+"): <b>"+rp(target)+"</b><br>"+
    "Sudah terkumpul: <b>"+rp(kini)+"</b> ("+persen.toFixed(1)+"%)<br>Kekurangan: <b>"+rp(kurang)+"</b></p>"+
    "<div class='bar'><i style='width:"+persen+"%'></i></div>"+
    "<p>Setoran bulanan untuk mencapai target:<br>dalam 12 bulan: <b>"+rp(kurang/12)+"</b><br>dalam 24 bulan: <b>"+rp(kurang/24)+"</b></p>"+
    "<p class='kecil'>Simpan dana darurat di rekening terpisah yang mudah dicairkan, bukan di instrumen yang nilainya naik-turun.</p>";
}
["d-pengeluaran","d-status","d-saat-ini"].forEach(function(id){ document.getElementById(id).addEventListener("input", hitungDarurat); });

function hitungSimulasi(){
  var target=num("s-target"), bulan=Math.max(1,num("s-bulan")), bunga=num("s-bunga")/100, awal=num("s-awal");
  var r=bunga/12, setoran;
  var tumbuhAwal=awal*Math.pow(1+r, bulan);
  if(r>0){ setoran=(target-tumbuhAwal)*r/(Math.pow(1+r, bulan)-1); }
  else { setoran=(target-awal)/bulan; }
  if(setoran<0) setoran=0;
  var baris="<table><tr><th>Bulan ke-</th><th class='r'>Saldo perkiraan</th></tr>";
  for(var m=6;m<=bulan;m+=6){
    var saldo=awal*Math.pow(1+r,m)+(r>0? setoran*(Math.pow(1+r,m)-1)/r : setoran*m);
    baris+="<tr><td>"+m+"</td><td class='r'>"+rp(saldo)+"</td></tr>";
  }
  var saldoAkhir=awal*Math.pow(1+r,bulan)+(r>0? setoran*(Math.pow(1+r,bulan)-1)/r : setoran*bulan);
  baris+="<tr><th>"+bulan+" (target)</th><th class='r'>"+rp(saldoAkhir)+"</th></tr></table>";
  document.getElementById("s-hasil").innerHTML=
    "<h3>Setoran yang dibutuhkan</h3><p>Setoran per bulan: <b>"+rp(setoran)+"</b><br>"+
    "Total setoran Anda: <b>"+rp(setoran*bulan)+"</b> di luar tabungan awal "+rp(awal)+".</p>"+baris+
    "<p class='kecil'>Perkiraan memakai imbal hasil tetap "+(bunga*100).toFixed(1)+"% per tahun. Imbal hasil nyata bisa berbeda.</p>";
}
["s-target","s-bulan","s-bunga","s-awal"].forEach(function(id){ document.getElementById(id).addEventListener("input", hitungSimulasi); });

bangunPos();
hitungKalkulator(); hitungRencana(); hitungDarurat(); hitungSimulasi();
rute();
</script>
</body>
</html>
"""

SECTIONS = [
    {"id": "beranda", "name": "Beranda", "purpose": "Gambaran umum, angka acuan utama, dan langkah memulai."},
    {"id": "kalkulator", "name": "Kalkulator Anggaran", "purpose": "Menghitung total pengeluaran, sisa tabungan, dan status anggaran dari 9 pos pengeluaran."},
    {"id": "rencana", "name": "Rencana 50/30/20", "purpose": "Membagi pendapatan menjadi kebutuhan 50%, keinginan 30%, tabungan 20%, dengan batas atas tiap pos."},
    {"id": "darurat", "name": "Dana Darurat", "purpose": "Menghitung target dana darurat 3-12 kali pengeluaran dan setoran bulanannya."},
    {"id": "simulasi", "name": "Simulasi Tabungan", "purpose": "Menghitung setoran bulanan untuk target dana dengan rumus anuitas dan tabel proyeksi."},
    {"id": "acuan", "name": "Angka Acuan", "purpose": "Tabel angka resmi BPS, Pemprov DKI, BPJS Kesehatan, dan PLN beserta contoh anggaran keluarga."},
    {"id": "tips", "name": "Tips", "purpose": "Delapan tips praktis pengelolaan uang keluarga."},
    {"id": "sumber", "name": "Sumber", "purpose": "Sumber angka, kaidah yang dipakai, dan cara kerja situs."},
]

DATA_SOURCES = [
    {"name": "UMP DKI Jakarta 2025", "value": "Rp5.396.761 per bulan", "source": "Pemprov DKI Jakarta, 2025"},
    {"name": "Inflasi tahun kalender 2024", "value": "1,57%", "source": "BPS, Januari 2025"},
    {"name": "Penduduk miskin September 2024", "value": "8,57% (24,06 juta jiwa)", "source": "BPS, 2025"},
    {"name": "Garis kemiskinan September 2024", "value": "Rp595.242 per kapita per bulan", "source": "BPS, 2025"},
    {"name": "Iuran BPJS Kesehatan kelas III dibayar peserta", "value": "Rp35.000 per orang per bulan", "source": "BPJS Kesehatan, 2024"},
    {"name": "Tarif listrik PLN R-1 1.300 VA", "value": "Rp1.444,70 per kWh", "source": "PLN, tarif dasar 2024"},
]

SCREENSHOTS = ["shots/desktop-beranda.png", "shots/desktop-kalkulator.png", "shots/mobile-beranda.png"]


def build_dossier(html_text):
    return {
        "site": SITE_TITLE,
        "tagline": SITE_TAGLINE,
        "competition": "best-household-budget-site-20261126-1457",
        "language": "id",
        "format": "Satu berkas HTML mandiri (CSS dan JavaScript sebaris), berjalan luring dari berkasnya sendiri, tanpa permintaan jaringan.",
        "entry_file": "app/" + INDEX_FILENAME,
        "sections": SECTIONS,
        "controls": [
            "Kalkulator: pendapatan, anggota keluarga, 9 pos pengeluaran, tombol contoh dan kosongkan; ringkasan, status, dan batang persen langsung terbarui.",
            "Rencana: pendapatan lewat kotak angka atau penggeser; ringkasan 50/30/20 dan tabel batas atas pos kebutuhan.",
            "Dana darurat: pengeluaran, keadaan penghasilan (3/6/9/12 bulan), dana saat ini; target, kekurangan, dan setoran 12/24 bulan.",
            "Simulasi: target, jangka bulan, imbal hasil tahunan, tabungan awal; setoran anuitas dan tabel proyeksi per 6 bulan.",
            "Navigasi hash antar 8 seksi dengan tautan aktif yang ditandai.",
        ],
        "data_sources": DATA_SOURCES,
        "screenshots": SCREENSHOTS,
        "files": {
            "app/" + INDEX_FILENAME: {
                "sha256": hashlib.sha256(html_text.encode("utf-8")).hexdigest(),
                "bytes": len(html_text.encode("utf-8")),
            }
        },
    }


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    root = os.path.dirname(os.path.abspath(__file__))
    dossier = build_dossier(HTML)
    dossier_text = json.dumps(dossier, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, INDEX_FILENAME), "w", encoding="utf-8") as fh:
            fh.write(HTML)
        with open(os.path.join(out_dir, DOSSIER_FILENAME), "w", encoding="utf-8") as fh:
            fh.write(dossier_text)
    else:
        app_dir = os.path.join(root, "app")
        os.makedirs(app_dir, exist_ok=True)
        with open(os.path.join(app_dir, INDEX_FILENAME), "w", encoding="utf-8") as fh:
            fh.write(HTML)
        with open(os.path.join(root, DOSSIER_FILENAME), "w", encoding="utf-8") as fh:
            fh.write(dossier_text)
    print("wrote", INDEX_FILENAME, len(HTML.encode("utf-8")), "bytes and dossier.json")


if __name__ == "__main__":
    main()

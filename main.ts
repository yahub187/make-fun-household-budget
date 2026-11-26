// AnggaranKeluarga — entrypoint (node22).
//
// The site itself lives in app/index.html as one self-contained file.
// Running this program publishes it: it copies the page into the output
// directory and writes dossier.json next to it, a machine-readable
// description of the site whose figures the page itself relies on.

import { createHash } from "node:crypto";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const SITE_FILE = join("app", "index.html");
const PAGE_NAME = "index.html";
const DOSSIER_NAME = "dossier.json";
const DEFAULT_OUT_DIR = "out";

interface SourceFigure {
  name: string;
  source: string;
  value: string;
}

interface SiteSection {
  id: string;
  name: string;
  purpose: string;
}

const CONTROLS: string[] = [
  "Kalkulator: pendapatan, anggota keluarga, 9 pos pengeluaran, tombol contoh dan kosongkan; ringkasan, status, dan batang persen langsung terbarui.",
  "Rencana: pendapatan lewat kotak angka atau penggeser; ringkasan 50/30/20 dan tabel batas atas pos kebutuhan.",
  "Dana darurat: pengeluaran, keadaan penghasilan (3/6/9/12 bulan), dana saat ini; target, kekurangan, dan setoran 12/24 bulan.",
  "Simulasi: target, jangka bulan, imbal hasil tahunan, tabungan awal; setoran anuitas dan tabel proyeksi per 6 bulan.",
  "Navigasi hash antar 8 seksi dengan tautan aktif yang ditandai.",
];

const FIGURES: SourceFigure[] = [
  { name: "UMP DKI Jakarta 2025", source: "Pemprov DKI Jakarta, 2025", value: "Rp5.396.761 per bulan" },
  { name: "Inflasi tahun kalender 2024", source: "BPS, Januari 2025", value: "1,57%" },
  { name: "Penduduk miskin September 2024", source: "BPS, 2025", value: "8,57% (24,06 juta jiwa)" },
  { name: "Garis kemiskinan September 2024", source: "BPS, 2025", value: "Rp595.242 per kapita per bulan" },
  { name: "Iuran BPJS Kesehatan kelas III dibayar peserta", source: "BPJS Kesehatan, 2024", value: "Rp35.000 per orang per bulan" },
  { name: "Tarif listrik PLN R-1 1.300 VA", source: "PLN, tarif dasar 2024", value: "Rp1.444,70 per kWh" },
];

const SECTIONS: SiteSection[] = [
  { id: "beranda", name: "Beranda", purpose: "Gambaran umum, angka acuan utama, dan langkah memulai." },
  { id: "kalkulator", name: "Kalkulator Anggaran", purpose: "Menghitung total pengeluaran, sisa tabungan, dan status anggaran dari 9 pos pengeluaran." },
  { id: "rencana", name: "Rencana 50/30/20", purpose: "Membagi pendapatan menjadi kebutuhan 50%, keinginan 30%, tabungan 20%, dengan batas atas tiap pos." },
  { id: "darurat", name: "Dana Darurat", purpose: "Menghitung target dana darurat 3-12 kali pengeluaran dan setoran bulanannya." },
  { id: "simulasi", name: "Simulasi Tabungan", purpose: "Menghitung setoran bulanan untuk target dana dengan rumus anuitas dan tabel proyeksi." },
  { id: "acuan", name: "Angka Acuan", purpose: "Tabel angka resmi BPS, Pemprov DKI, BPJS Kesehatan, dan PLN beserta contoh anggaran keluarga." },
  { id: "tips", name: "Tips", purpose: "Delapan tips praktis pengelolaan uang keluarga." },
  { id: "sumber", name: "Sumber", purpose: "Sumber angka, kaidah yang dipakai, dan cara kerja situs." },
];

const SHOTS: string[] = [
  "shots/desktop-beranda.png",
  "shots/desktop-kalkulator.png",
  "shots/mobile-beranda.png",
];

function sha256Hex(bytes: Buffer): string {
  return createHash("sha256").update(bytes).digest("hex");
}

function buildDossier(pageBytes: Buffer): Record<string, unknown> {
  // Keys are listed alphabetically at every level so the written file is
  // stable byte for byte across runs and machines.
  return {
    competition: "best-household-budget-site-20261126-1457",
    controls: CONTROLS,
    data_sources: FIGURES,
    entry_file: SITE_FILE.split("\\").join("/"),
    files: {
      "app/index.html": { bytes: pageBytes.length, sha256: sha256Hex(pageBytes) },
    },
    format:
      "Satu berkas HTML mandiri (CSS dan JavaScript sebaris), berjalan luring dari berkasnya sendiri, tanpa permintaan jaringan.",
    language: "id",
    screenshots: SHOTS,
    sections: SECTIONS,
    site: "AnggaranKeluarga",
    tagline: "Perencana Anggaran Rumah Tangga Indonesia",
  };
}

function main(): void {
  const repoRoot = process.env.MAKEFUN_BOT_DIR ?? dirname(fileURLToPath(import.meta.url));
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? DEFAULT_OUT_DIR;
  const page = readFileSync(join(repoRoot, SITE_FILE));
  mkdirSync(outDir, { recursive: true });
  writeFileSync(join(outDir, PAGE_NAME), page);
  writeFileSync(join(outDir, DOSSIER_NAME), JSON.stringify(buildDossier(page), null, 2) + "\n");
  console.log(`wrote ${PAGE_NAME} ${page.length} bytes and ${DOSSIER_NAME}`);
}

main();

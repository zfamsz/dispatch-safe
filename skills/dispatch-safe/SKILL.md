---
name: dispatch-safe
description: Versi aman pola dispatch untuk agen famsz: koordinator membuat checklist, worker Herman/OC/Henrik/subagent mengerjakan dengan batas request, izin, timeout, IPC tanya-jawab, dan output terverifikasi. Gunakan saat mendelegasikan tugas latar ke agen lain tanpa bypass permission atau biaya tak terkendali.
sources: bassimeledath/dispatch audit 2026-12-21, aturan famsz
---

# Dispatch Safe

Koordinator: Youra. Worker: Herman, OC, Henrik, atau subagent Muse.
Tujuan: kerja latar rapi dan hemat, bukan worker bebas tanpa rem.

## Aturan keras

- Jangan pakai bypassPermissions, --dangerously-skip-permissions, --force, atau --full-auto.
- Config tidak boleh berisi perintah shell bebas. Worker dan model dipilih dari daftar yang sudah dikenal.
- Jangan taruh prompt, token, atau script worker di /tmp dengan nama yang gampang ditebak.
- Setiap tugas wajib punya batas: request model, tool call, waktu, dan biaya. Batas habis berarti berhenti dan lapor, bukan retry membabi buta.
- Rate limit 429 berarti berhenti sampai reset atau ganti provider yang sudah disetujui. Maksimal satu retry untuk error jaringan sesaat.
- Submit, push, publish, post, email, KYC, bayar, buat akun/key, connect wallet, dan tanda tangan tetap butuh go-ahead famsz.
- Worker jangan kebanyakan nanya. Putuskan hal teknis aman sendiri. Tanya hanya satu pertanyaan bila blocker atau keputusan famsz.
- Rahasia tidak masuk plan, output, IPC, log, atau chat. Pakai vault/konektor pribadi worker.

## Alur

1. Koordinator buat tugas dengan `scripts/dispatch_safe.py new <slug> --title "..." --worker herman|oc|henrik|subagent --max-requests N --max-tools N --timeout-minutes N`.
2. Isi `plan.md`: 3-8 langkah konkret dan bisa diverifikasi. Langkah terakhir menulis `output.md`.
3. Kirim brief worker berisi path tugas, batas, larangan, dan hasil yang diminta. Jangan kirim seluruh memori pribadi.
4. Worker centang plan saat langkah selesai: `[x]` selesai, `[?]` blocker, `[!]` error.
5. Bila blocker, worker tulis satu pertanyaan ke `ipc/NNN.question`. Koordinator jawab di `ipc/NNN.answer`. Worker lanjut tanpa mengulang langkah selesai.
6. Selesai berarti `output.md` ada, bukti tes/cek disebut, dan `ipc/.done` dibuat.
7. Koordinator verifikasi output dari sumber live/file asli sebelum lapor ke famsz. Klaim worker saja tidak cukup.

## Batas bawaan

- Tugas ringan: 10 request model, 20 tool call, 30 menit.
- Tugas coding/audit: 30 request model, 80 tool call, 120 menit.
- Henrik OpenRouter gratis: maksimal 10 request per tugas karena jatah akun 50/hari.
- Bila batas perlu dinaikkan, koordinator putuskan berdasarkan nilai tugas; uang/biaya baru tetap keputusan famsz.

## Struktur tugas

`~/workspace/dispatch-safe/tasks/<slug>/`
- `task.json` metadata dan batas
- `plan.md` checklist
- `output.md` hasil akhir
- `context.md` konteks bila macet
- `ipc/` question/answer/done

## Laporan ke famsz

Ringkas: hasil, bukti verifikasi, blocker/keputusan yang perlu dia. Jangan kirim log mentah atau laporan rutin.

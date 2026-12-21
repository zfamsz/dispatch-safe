#!/usr/bin/env python3
import argparse, json, pathlib, re, sys, datetime
ROOT=pathlib.Path.home()/'workspace/dispatch-safe/tasks'
def slugify(s):
 s=re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
 if not s: raise SystemExit('slug kosong')
 return s
def new(a):
 slug=slugify(a.slug); d=ROOT/slug
 if d.exists(): raise SystemExit(f'tugas sudah ada: {d}')
 (d/'ipc').mkdir(parents=True)
 meta={'slug':slug,'title':a.title,'worker':a.worker,'max_requests':a.max_requests,'max_tools':a.max_tools,'timeout_minutes':a.timeout_minutes,'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'planned'}
 (d/'task.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
 (d/'plan.md').write_text(f"# {a.title}\n\n- [ ] Langkah pertama yang konkret dan bisa diverifikasi\n- [ ] Tulis hasil dan bukti verifikasi ke output.md\n")
 (d/'output.md').write_text('# Hasil\n\nBelum selesai.\n')
 print(d)
def status(a):
 d=ROOT/slugify(a.slug)
 print((d/'task.json').read_text())
 print((d/'plan.md').read_text())
 print('done:',(d/'ipc/.done').exists())
p=argparse.ArgumentParser(); sub=p.add_subparsers(required=True)
n=sub.add_parser('new'); n.add_argument('slug'); n.add_argument('--title',required=True); n.add_argument('--worker',choices=['herman','oc','henrik','subagent'],required=True); n.add_argument('--max-requests',type=int,default=10); n.add_argument('--max-tools',type=int,default=20); n.add_argument('--timeout-minutes',type=int,default=30); n.set_defaults(fn=new)
s=sub.add_parser('status'); s.add_argument('slug'); s.set_defaults(fn=status)
a=p.parse_args(); a.fn(a)

import Link from "next/link";
import { Sparkles, Wand2, Layers3, FileImage } from "lucide-react";
import { Button } from "@/components/ui/button";

export default function HomePage() {
  return (
    <main className="min-h-screen bg-[radial-gradient(circle_at_top,#ede9fe,transparent_38%),#f8fafc]">
      <section className="mx-auto flex min-h-screen max-w-6xl flex-col items-center justify-center px-6 text-center">
        <div className="mb-6 inline-flex items-center gap-2 rounded-full border border-violet-200 bg-white/70 px-4 py-2 text-sm text-violet-700 shadow-sm">
          <Sparkles size={16} /> AI 电商海报设计助手
        </div>
        <h1 className="max-w-4xl text-5xl font-black tracking-tight text-slate-950 md:text-7xl">
          生成好看的海报，分层编辑，并导出 PSD 给设计师微调
        </h1>
        <p className="mt-6 max-w-2xl text-lg leading-8 text-slate-600">
          专注一个闭环：商品信息输入 → AI 生成 4 张初稿 → 智能分层 → 文字/图层编辑 → PNG/JPG/PSD 导出。
        </p>
        <div className="mt-10 flex gap-3">
          <Link href="/projects/new"><Button className="bg-brand hover:bg-violet-700">创建第一个项目</Button></Link>
          <Link href="/projects"><Button className="bg-white text-slate-900 hover:bg-slate-100">查看项目</Button></Link>
        </div>
        <div className="mt-16 grid w-full gap-4 md:grid-cols-3">
          {[
            [Wand2, "AI 生成", "通义万相生成 4 张电商广告初稿"],
            [Layers3, "智能分层", "背景、商品、文字层重建为可编辑结构"],
            [FileImage, "PSD 导出", "输出 Photoshop 可继续微调的分层文件"]
          ].map(([Icon, title, desc]) => (
            <div key={String(title)} className="rounded-3xl border border-white bg-white/70 p-6 text-left shadow-sm backdrop-blur">
              <Icon className="mb-4 text-brand" size={28} />
              <h3 className="text-lg font-bold">{String(title)}</h3>
              <p className="mt-2 text-sm leading-6 text-slate-600">{String(desc)}</p>
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}

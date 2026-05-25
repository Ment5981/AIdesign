"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { api, Project, Version } from "@/lib/api";
import { Button } from "@/components/ui/button";

export default function ProjectDetailPage() {
  const params = useParams<{ id: string }>();
  const [project, setProject] = useState<Project | null>(null);
  const [versions, setVersions] = useState<Version[]>([]);
  const [prompt, setPrompt] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    api<Project>(`/projects/${params.id}`).then(setProject).catch((err) => setError(err.message));
  }, [params.id]);

  async function generate() {
    setLoading(true);
    setError("");
    try {
      const result = await api<{ prompt: string; versions: Version[] }>("/generate", {
        method: "POST",
        body: JSON.stringify({ project_id: params.id, count: 4 })
      });
      setPrompt(result.prompt);
      setVersions(result.versions);
    } catch (err) {
      setError(err instanceof Error ? err.message : "生成失败");
    } finally {
      setLoading(false);
    }
  }

  async function layer(versionId: string) {
    setLoading(true);
    try {
      const result = await api<{ id: string }>(`/layer/${versionId}`, { method: "POST" });
      window.location.href = `/editor/${result.id}`;
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="mx-auto max-w-6xl px-6 py-10">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-black">{project?.name ?? "项目"}</h1>
          <p className="mt-2 text-slate-500">生成 4 张初稿，选择一张进入智能分层编辑</p>
        </div>
        <Button onClick={generate} disabled={loading}>{loading ? "处理中..." : "生成 4 张初稿"}</Button>
      </div>
      {error && <div className="mt-6 rounded-xl bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      {prompt && <div className="mt-6 rounded-2xl bg-violet-50 p-4 text-sm leading-6 text-violet-900">{prompt}</div>}
      <div className="mt-8 grid gap-5 md:grid-cols-2 xl:grid-cols-4">
        {versions.map((version, index) => (
          <div key={version.id} className="overflow-hidden rounded-3xl border border-slate-200 bg-white shadow-sm">
            <img src={version.image_url} alt={`初稿 ${index + 1}`} className="aspect-square w-full bg-slate-100 object-cover" />
            <div className="space-y-3 p-4">
              <div className="font-bold">初稿 {index + 1}</div>
              <Button className="w-full" onClick={() => layer(version.id)} disabled={loading}>进入精修</Button>
            </div>
          </div>
        ))}
      </div>
      <Link href="/projects" className="mt-10 inline-block text-sm text-slate-500">返回项目列表</Link>
    </main>
  );
}

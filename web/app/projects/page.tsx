"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api, Project } from "@/lib/api";
import { Button } from "@/components/ui/button";

export default function ProjectsPage() {
  const [projects, setProjects] = useState<Project[]>([]);
  const [error, setError] = useState("");

  useEffect(() => {
    api<Project[]>("/projects?user_id=demo-user")
      .then(setProjects)
      .catch((err) => setError(err.message));
  }, []);

  return (
    <main className="mx-auto max-w-6xl px-6 py-10">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-black">项目</h1>
          <p className="mt-2 text-slate-500">管理你的 AI 电商海报项目</p>
        </div>
        <Link href="/projects/new"><Button>新建项目</Button></Link>
      </div>
      {error && <div className="mt-6 rounded-xl bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <div className="mt-8 grid gap-4 md:grid-cols-3">
        {projects.map((project) => (
          <Link key={project.id} href={`/projects/${project.id}`} className="rounded-3xl border border-slate-200 bg-white p-5 shadow-sm hover:shadow-md">
            <h2 className="font-bold">{project.name}</h2>
            <p className="mt-2 text-sm text-slate-500">{project.width} × {project.height}</p>
          </Link>
        ))}
      </div>
    </main>
  );
}

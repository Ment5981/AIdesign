"use client";

import { useRouter } from "next/navigation";
import { FormEvent, useState } from "react";
import { api, Project } from "@/lib/api";
import { Button } from "@/components/ui/button";
import { Input, Textarea } from "@/components/ui/input";

export default function NewProjectPage() {
  const router = useRouter();
  const [loading, setLoading] = useState(false);

  async function submit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setLoading(true);
    const form = new FormData(e.currentTarget);
    const project = await api<Project>("/projects", {
      method: "POST",
      body: JSON.stringify({
        user_id: "demo-user",
        name: String(form.get("name")),
        width: Number(form.get("width")),
        height: Number(form.get("height")),
        product_info: {
          title: String(form.get("title")),
          selling_points: String(form.get("selling_points")),
          offer: String(form.get("offer")),
          cta: String(form.get("cta")),
          style: String(form.get("style"))
        }
      })
    });
    router.push(`/projects/${project.id}`);
  }

  return (
    <main className="mx-auto max-w-3xl px-6 py-10">
      <h1 className="text-3xl font-black">新建电商海报项目</h1>
      <form onSubmit={submit} className="mt-8 space-y-5 rounded-3xl bg-white p-6 shadow-sm">
        <Input name="name" placeholder="项目名称，如：玻尿酸精华主图" required />
        <div className="grid gap-4 md:grid-cols-2">
          <Input name="width" type="number" defaultValue={1080} required />
          <Input name="height" type="number" defaultValue={1080} required />
        </div>
        <Input name="title" placeholder="商品标题" required />
        <Textarea name="selling_points" placeholder="核心卖点，如：高保湿、敏感肌可用、清爽不黏腻" rows={4} />
        <Input name="offer" placeholder="优惠信息，如：限时 2 件 8 折" />
        <Input name="cta" placeholder="CTA，如：立即购买" defaultValue="立即购买" />
        <Textarea name="style" placeholder="视觉风格，如：高端护肤、清透蓝白、科技感" rows={3} />
        <Button disabled={loading}>{loading ? "创建中..." : "创建项目"}</Button>
      </form>
    </main>
  );
}

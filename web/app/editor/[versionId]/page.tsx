"use client";

import { useParams } from "next/navigation";
import dynamic from "next/dynamic";
import { useEffect, useState } from "react";
import { LayerPanel } from "@/components/editor/LayerPanel";
import { PropertyPanel } from "@/components/editor/PropertyPanel";
import { api, LayersJson } from "@/lib/api";
import { Button } from "@/components/ui/button";

const DesignCanvas = dynamic(() => import("@/components/editor/DesignCanvas").then((mod) => mod.DesignCanvas), {
  ssr: false
});

export default function EditorPage() {
  const params = useParams<{ versionId: string }>();
  const [layers, setLayers] = useState<LayersJson | null>(null);
  const [selectedId, setSelectedId] = useState<string>();
  const [exporting, setExporting] = useState(false);

  useEffect(() => {
    api<{ id: string; layers_json: LayersJson }>(`/versions/${params.versionId}`)
      .then((result) => {
        setLayers(result.layers_json);
        setSelectedId(result.layers_json.layers[0]?.id);
      })
      .catch(() => undefined);
  }, [params.versionId]);

  async function exportFile(format: "png" | "jpg" | "psd") {
    setExporting(true);
    try {
      const result = await api<{ url: string }>("/export", {
        method: "POST",
        body: JSON.stringify({ version_id: params.versionId, format })
      });
      alert(`导出完成：${result.url}`);
    } finally {
      setExporting(false);
    }
  }

  if (!layers) {
    return <main className="grid min-h-screen place-items-center text-slate-500">正在加载编辑器...</main>;
  }

  return (
    <main className="min-h-screen bg-slate-100">
      <header className="flex items-center justify-between border-b border-slate-200 bg-white px-6 py-4">
        <div>
          <h1 className="font-black">AI Design Copilot 编辑器</h1>
          <p className="text-sm text-slate-500">文字、图层与 PSD 导出 MVP</p>
        </div>
        <div className="flex gap-2">
          <Button className="bg-white text-slate-900 hover:bg-slate-100" onClick={() => exportFile("png")} disabled={exporting}>导出 PNG</Button>
          <Button className="bg-white text-slate-900 hover:bg-slate-100" onClick={() => exportFile("jpg")} disabled={exporting}>导出 JPG</Button>
          <Button onClick={() => exportFile("psd")} disabled={exporting}>导出 PSD</Button>
        </div>
      </header>
      <div className="flex gap-4 p-4">
        <LayerPanel layers={layers.layers} selectedId={selectedId} onSelect={setSelectedId} />
        <section className="min-w-0 flex-1"><DesignCanvas value={layers} selectedId={selectedId} onSelect={setSelectedId} /></section>
        <PropertyPanel value={layers} selectedId={selectedId} onChange={setLayers} />
      </div>
    </main>
  );
}

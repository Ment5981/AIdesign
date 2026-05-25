"use client";

import { Layer, LayersJson } from "@/lib/api";
import { Input, Textarea } from "@/components/ui/input";

export function PropertyPanel({ value, selectedId, onChange }: { value: LayersJson; selectedId?: string; onChange: (next: LayersJson) => void }) {
  const layer = value.layers.find((item) => item.id === selectedId);

  function patch(patchValue: Partial<Layer>) {
    if (!layer) return;
    onChange({ ...value, layers: value.layers.map((item) => (item.id === layer.id ? { ...item, ...patchValue } : item)) });
  }

  return (
    <aside className="w-80 shrink-0 rounded-3xl border border-slate-200 bg-white p-4 shadow-sm">
      <h2 className="mb-4 font-bold">属性</h2>
      {!layer && <p className="text-sm text-slate-500">请选择一个图层</p>}
      {layer && (
        <div className="space-y-3">
          <Input value={layer.name} onChange={(e) => patch({ name: e.target.value })} />
          {layer.type === "text" && (
            <>
              <Textarea value={layer.text ?? ""} onChange={(e) => patch({ text: e.target.value })} rows={4} />
              <Input type="number" value={layer.size ?? 48} onChange={(e) => patch({ size: Number(e.target.value) })} />
              <Input type="color" value={layer.color ?? "#111111"} onChange={(e) => patch({ color: e.target.value })} />
            </>
          )}
          <div className="grid grid-cols-2 gap-2">
            <Input type="number" value={layer.x} onChange={(e) => patch({ x: Number(e.target.value) })} />
            <Input type="number" value={layer.y} onChange={(e) => patch({ y: Number(e.target.value) })} />
            <Input type="number" value={layer.w} onChange={(e) => patch({ w: Number(e.target.value) })} />
            <Input type="number" value={layer.h} onChange={(e) => patch({ h: Number(e.target.value) })} />
          </div>
          <label className="flex items-center gap-2 text-sm">
            <input type="checkbox" checked={layer.locked} onChange={(e) => patch({ locked: e.target.checked })} /> 锁定图层
          </label>
        </div>
      )}
    </aside>
  );
}

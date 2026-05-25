"use client";

import { Eye, Lock, Type, ImageIcon } from "lucide-react";
import { Layer } from "@/lib/api";

export function LayerPanel({ layers, selectedId, onSelect }: { layers: Layer[]; selectedId?: string; onSelect: (id: string) => void }) {
  return (
    <aside className="w-72 shrink-0 rounded-3xl border border-slate-200 bg-white p-4 shadow-sm">
      <h2 className="mb-4 font-bold">图层</h2>
      <div className="space-y-2">
        {[...layers].reverse().map((layer) => (
          <button
            key={layer.id}
            onClick={() => onSelect(layer.id)}
            className={`flex w-full items-center gap-3 rounded-2xl px-3 py-3 text-left text-sm ${selectedId === layer.id ? "bg-violet-50 text-violet-700" : "hover:bg-slate-50"}`}
          >
            {layer.type === "text" ? <Type size={16} /> : <ImageIcon size={16} />}
            <span className="flex-1 truncate">{layer.name}</span>
            {layer.locked ? <Lock size={14} /> : <Eye size={14} />}
          </button>
        ))}
      </div>
    </aside>
  );
}

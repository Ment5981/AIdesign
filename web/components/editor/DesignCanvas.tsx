"use client";

import { Image as KonvaImage, Layer as KonvaLayer, Stage, Text as KonvaText } from "react-konva";
import useImage from "use-image";
import { Layer, LayersJson } from "@/lib/api";

function RemoteImage({ layer }: { layer: Layer }) {
  const [image] = useImage(layer.src ?? "", "anonymous");
  return image ? <KonvaImage image={image} x={layer.x} y={layer.y} width={layer.w} height={layer.h} rotation={layer.rotation} draggable={!layer.locked} /> : null;
}

export function DesignCanvas({ value, selectedId, onSelect }: { value: LayersJson; selectedId?: string; onSelect: (id: string) => void }) {
  return (
    <div className="overflow-auto rounded-3xl bg-slate-200 p-6">
      <Stage width={value.width} height={value.height} className="mx-auto bg-white shadow-2xl">
        <KonvaLayer>
          {value.layers.map((layer) => {
            if (layer.type === "text") {
              return (
                <KonvaText
                  key={layer.id}
                  x={layer.x}
                  y={layer.y}
                  width={layer.w}
                  height={layer.h}
                  text={layer.text ?? ""}
                  fontSize={layer.size ?? 48}
                  fill={layer.color ?? "#111111"}
                  rotation={layer.rotation}
                  draggable={!layer.locked}
                  stroke={selectedId === layer.id ? "#7c3aed" : undefined}
                  strokeWidth={selectedId === layer.id ? 1 : 0}
                  onClick={() => onSelect(layer.id)}
                  onTap={() => onSelect(layer.id)}
                />
              );
            }
            return <RemoteImage key={layer.id} layer={layer} />;
          })}
        </KonvaLayer>
      </Stage>
    </div>
  );
}

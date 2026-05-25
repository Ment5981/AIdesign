const API_BASE = process.env.NEXT_PUBLIC_API_BASE ?? "http://localhost:8000";

export async function api<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers ?? {})
    }
  });
  if (!res.ok) {
    throw new Error(await res.text());
  }
  return res.json() as Promise<T>;
}

export type Project = {
  id: string;
  user_id: string;
  name: string;
  width: number;
  height: number;
  product_info: Record<string, unknown>;
};

export type Version = {
  id: string;
  image_url: string;
  layers_json?: LayersJson;
};

export type Layer = {
  id: string;
  type: "text" | "image" | "bg";
  name: string;
  src?: string;
  text?: string;
  font?: string;
  size?: number;
  color?: string;
  x: number;
  y: number;
  w: number;
  h: number;
  rotation: number;
  locked: boolean;
};

export type LayersJson = {
  width: number;
  height: number;
  layers: Layer[];
};

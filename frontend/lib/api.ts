export const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000/api/v1";

export async function getTodayBriefing() {
  const res = await fetch(`${API_BASE}/briefings/today`, { cache: "no-store" });
  if (!res.ok) throw new Error("Failed to fetch briefing");
  return res.json();
}

import { DailyBriefing } from "./components/daily-briefing";
import { PriorityTasks } from "./components/priority-tasks";

export default function HomePage() {
  return (
    <main className="min-h-screen bg-slate-950 text-slate-100 grid grid-cols-12">
      <aside className="col-span-2 border-r border-slate-800 p-4">Today | Tasks | Emails | Analytics | AI Chat</aside>
      <section className="col-span-8 p-6 space-y-6">
        <DailyBriefing />
        <PriorityTasks />
      </section>
      <aside className="col-span-2 border-l border-slate-800 p-4">Productivity | Recommendations | Follow-ups</aside>
    </main>
  );
}

const tasks = [
  { title: "Send client proposal", priority: "Critical" },
  { title: "Review budget changes", priority: "High" },
];

export function PriorityTasks() {
  return (
    <div className="rounded-xl border border-slate-800 p-4">
      <h2 className="text-lg font-semibold">Priority Tasks</h2>
      <ul className="mt-3 space-y-2">
        {tasks.map((task) => (
          <li key={task.title} className="flex justify-between text-slate-300">
            <span>{task.title}</span>
            <span>{task.priority}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}

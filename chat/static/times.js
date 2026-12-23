/* Shows every <time> in the reader's own timezone. */
const sameDay = (a, b) => a.toDateString() === b.toDateString();

const dayName = (date) => {
  const now = new Date();
  if (sameDay(date, now)) return "Today";
  now.setDate(now.getDate() - 1);
  if (sameDay(date, now)) return "Yesterday";
  return date.toLocaleDateString([], { day: "numeric", month: "short" });
};

const clock = (date) => date.toLocaleTimeString([], { hour: "numeric", minute: "2-digit" });

for (const time of document.querySelectorAll("time")) {
  const date = new Date(time.dateTime);
  const today = sameDay(date, new Date());
  time.textContent = "day" in time.dataset && !today ? dayName(date) : clock(date);
}

# 🧠 Jarvis AI Core — Lite Edition v1.0  
> A modular, memory-enabled AI system designed to simulate intelligent command processing, learning, and system awareness.  

---

## ⚙️ Overview  

Jarvis AI Core — Lite Edition is a **self-learning command-line assistant** built entirely in Python.  
It processes user commands, learns new ones through natural input, logs activities automatically, and maintains persistent memory across sessions.  

This marks the **first core milestone** in building your future **AI Operating Framework (Jarvis v2.0)**.  

---

## 🚀 Features  

- 🤖 **Command Recognition Engine** – Understands and executes built-in AI commands.  
- 🧠 **Memory System (JSON-based)** – Saves and recalls learned and unknown commands.  
- 🕗 **Smart Decorators** – `@log_activity` automatically logs execution time and timestamps.  
- ⚡ **Self-Learning Behavior** – Can learn new triggers via `teach` syntax.  
- 🎨 **Colored Terminal UI** – Uses ANSI codes for a futuristic console experience.  
- 💾 **Activity Log** – Maintains an internal history of all AI actions.  
- 🧹 **Memory Management** – Easily clear, reload, or summarize the memory system.  

---

## 🧩 Available Commands  

| Command | Description |
|----------|-------------|
| `time` | Returns the current time 🕒 |
| `date` | Returns today’s date 📅 |
| `quote` | Shares a motivational quote 💡 |
| `joke` | Prints a programming joke 😄 |
| `battery` | Shows a simulated battery status 🔋 |
| `teach <trigger>::<response>` | Teaches Jarvis a new command 🧠 |
| `summarize memory` | Displays AI’s internal memory summary 📖 |
| `clear memory` | Clears all stored memory and logs 🧹 |
| `help` | Lists all supported commands 🧾 |
| `exit / shutdown / thank you` | Gracefully terminates Jarvis 📴 |

---

## 💡 Example Session  

```bash
🤖 Jarvis AI Core — Lite Edition v1.0
------------------------------------------
You: time
🤖 Jarvis: The current time is 09:14:21 🕗

You: teach greet::Hello Jay! How can I help today?
🤖 Jarvis: Learned trigger 'greet'.

You: greet
🤖 Jarvis: Hello Jay! How can I help today?

You: summarize memory
🤖 Jarvis:
Memory summary:
  Known commands: 3
  Unknown commands: 0
  Total items: 3
  System health: Optimal

👋 Jarvis: Goodbye!

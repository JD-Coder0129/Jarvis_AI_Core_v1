
"""
Jarvis AI Core — Lite Edition v1.0
----------------------------------
Author : Jay (Curious Coder)
Description : A self-learning, memory-enabled Python AI assistant that
              processes user commands, logs activity, and evolves with usage.
Date : 2025-10-05
"""

from datetime import datetime
import time
import random
import os
import json
import sys
from functools import wraps

# Try to enable ANSI escape processing on Windows for colored output
def _enable_ansi_windows():
    if sys.platform.startswith("win"):
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            handle = kernel32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE = -11
            mode = ctypes.c_uint()
            if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
                ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004
                new_mode = mode.value | ENABLE_VIRTUAL_TERMINAL_PROCESSING
                kernel32.SetConsoleMode(handle, new_mode)
        except Exception:
            pass

_enable_ansi_windows()

# ANSI color codes (will be no-op if terminal doesn't support them)
RESET = "\033[0m"
BOLD = "\033[1m"
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"

def colored(text, color):
    return f"{color}{text}{RESET}"

def log_activity(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = datetime.now()
        start_ts = time.time()
        # suppress console print for specific functions but still record timing
        if func.__name__ not in ("process_command", "save_memory"):
            timestamp = colored(start_time.strftime("[%Y-%m-%d %H:%M:%S]"), CYAN)
            print(f"{timestamp} {colored('Executing', MAGENTA)} {colored(func.__name__, BOLD)}")
        result = func(*args, **kwargs)
        duration = round(time.time() - start_ts, 2)
        # store record on instance if available (first arg is self for methods)
        if args and hasattr(args[0], "activity_log"):
            try:
                args[0].activity_log.append({
                    "timestamp": start_time.isoformat(),
                    "function": func.__name__,
                    "duration_s": duration
                })
            except Exception:
                pass
        return result
    return wrapper


class Jarviscore:
    def __init__(self):
        # memory file saved next to script (fallback to current dir)
        self.memory_file = "ai_memory.json"

        self.known_commands = []
        self.unknown_commands = []
        # activity log for recording execution durations (kept in memory file)
        self.activity_log = []

        # interactive responses mapped to methods
        self.response = {
            "time": self.get_time,
            "date": self.get_date,
            "quote": self.get_quote,
            "battery": self.get_battery_status,
            "help": self.get_help,
            "joke": self.get_joke,
            "memory": self.summarise_memory,
        }

    @property
    def memory_count(self):
        return len(self.known_commands) + len(self.unknown_commands)

    @property
    def system_health(self):
        return "Optimal" if self.memory_count < 10 else "Heavy Load"

    def get_time(self):
        return f"The current time is {datetime.now().strftime('%H:%M:%S')} 🕗"

    def get_date(self):
        return f"Today is {datetime.now().strftime('%Y-%m-%d')} 📅"
                                          
    def get_quote(self):
        quotes = [
            "The best way to predict the future is to invent it.",
            "Code is like humor — it works best when it’s simple.",
            "Dream big. Code bigger.",
            "Small steps every day lead to big things."
        ]
        return random.choice(quotes)

    def get_battery_status(self):
        # Simulated battery status so script has no external deps
        pct = random.randint(20, 100)
        status = "Charging" if pct > 95 else "Discharging"
        return f"{pct}% ({status})"

    def get_joke(self):
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs.",
            "There are 10 types of people in the world: those who understand binary and those who don't.",
            "Debugging: Being the detective in a crime movie where you are also the murderer."
        ]
        return random.choice(jokes)

    def get_help(self):
        cmds = sorted(list(self.response.keys()) + [
            "teach <trigger>::<response>  -- teach Jarvis a new trigger",
            "clear memory                -- clear saved memory",
            "exit / shutdown / thank you -- exit Jarvis"
        ])
        return "Available commands:\n" + "\n".join(cmds)

    @log_activity
    def save_memory(self):
        data = {
            "known_commands": self.known_commands,
            "unknown_commands": self.unknown_commands,
            "activity_log": self.activity_log,
        }
        try:
            with open(self.memory_file, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=2)
            # Inform where memory was saved (colored + emoji)
            # print(colored(f"💾 Memory saved to: {self.memory_file}", GREEN))
        except Exception as e:
            print(colored("Failed to save memory:", RED), e)

    def load_memory(self):
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, "r", encoding="utf-8") as file:
                    data = json.load(file)
                    self.known_commands = data.get("known_commands", [])
                    self.unknown_commands = data.get("unknown_commands", [])
                    self.activity_log = data.get("activity_log", [])
            except Exception as e:
                print(colored("Failed to load memory:", RED), e)

    @log_activity
    def process_command(self, command):
        command = command.strip()
        if not command:
            return

        lower = command.lower()

        # teach new trigger: format "teach trigger::response"
        if lower.startswith("teach "):
            body = command[6:].strip()
            if "::" in body:
                trigger, resp = [part.strip() for part in body.split("::", 1)]
                if trigger:
                    self.response[trigger.lower()] = (lambda r=resp: r)
                    self.known_commands.append(command)
                    self.save_memory()
                    print(colored(f"🤖 Jarvis: Learned trigger '{trigger}'.", BLUE))
                    return
            print(colored("⚠️ Jarvis: Invalid teach format. Use: teach trigger::response", YELLOW))
            return

        # clear memory (both known and unknown)
        if lower == "clear memory":
            self.known_commands = []
            self.unknown_commands = []
            self.save_memory()
            print(colored("🧹 Jarvis: Memory cleared.", MAGENTA))
            return

        # direct keyword matching (simple contains)
        matched = [key for key in self.response.keys() if key in lower]

        if matched:
            key = matched[0]
            func_or_value = self.response.get(key)
            try:
                response = func_or_value() if callable(func_or_value) else str(func_or_value)
            except Exception:
                response = str(func_or_value)
            self.known_commands.append(command)
            print(colored(f"🤖 Jarvis: {response}", BLUE))
            # optionally save frequently or leave for exit
            self.save_memory()
            return

        # not matched: remember unknown
        print(colored("🤔 Jarvis: I don’t know that yet, but I’ll remember it. 🧠", YELLOW))
        self.unknown_commands.append(command)
        self.save_memory()

    def summarise_memory(self):
        total_known = len(self.known_commands)
        total_unknown = len(self.unknown_commands)
        return (
            f"Memory summary:\n"
            f"  Known commands: {total_known}\n"
            f"  Unknown commands: {total_unknown}\n"
            f"  Total items: {total_known + total_unknown}\n"
            f"  System health: {self.system_health}"
        )

    def print_session_summary(self):
        print(colored("\n------------------------------------------------", CYAN))
        # Pretty print known and unknown commands at end of conversation
        print(colored("📚 Session Summary", BOLD + CYAN))
        print(colored(self.summarise_memory(), MAGENTA))
        # Show where memory is saved
        print(colored(f"💾 Saved memory file: {self.memory_file}", GREEN))
        # Print lists (limit large output)
        def _print_list(title, items, color):
            print(colored(f"\n{title} ({len(items)}):", BOLD + color))
            if not items:
                print(colored("  — None", color))
                return
            max_show = 30
            for i, item in enumerate(items[:max_show], 1):
                print(colored(f"  {i}. {item}", color))
            if len(items) > max_show:
                    print(colored(f"  ... and {len(items) - max_show} more", color))
        print(colored("------------------------------------------------", CYAN))
        print(colored("\n------------------------------------------------", CYAN))
        _print_list("Known commands", self.known_commands, BLUE)
        _print_list("Unknown commands", self.unknown_commands, YELLOW)
        print(colored("------------------------------------------------", CYAN))

    def start(self):
        print(colored("🤖 Jarvis AI Core — Lite Edition v1.0", BOLD + CYAN))
        print(colored("------------------------------------------", CYAN))
        try:
            while True:
                try:
                    user_input = input(colored("You: ", BOLD + GREEN)).strip()
                except EOFError:
                    # handle EOF in input gracefully
                    user_input = ""
                if not user_input:
                    continue
                if user_input.lower() in ["exit", "shutdown", "thank you", "quit"]:
                    self.save_memory()
                    print(colored("👋 Jarvis: Goodbye!", MAGENTA))
                    # print known/unknown lists and memory file path
                    self.print_session_summary()
                    break
                self.process_command(user_input)
        except (KeyboardInterrupt, EOFError):
            self.save_memory()
            print(colored("\n👋 Jarvis: Goodbye!", MAGENTA))
            self.print_session_summary()


if __name__ == "__main__":
    jarvis = Jarviscore()
    jarvis.load_memory()
    jarvis.start()
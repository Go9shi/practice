import subprocess
import sys
import os

def run_command(cmd, error_msg="Ошибка при выполнении команды."):
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"❌ {error_msg}")
        print(f"Код ошибки: {e.returncode}")
        print(f"Вывод ошибки: {e.stderr}")
        sys.exit(1)

def get_current_branch():
    return run_command("git branch --show-current", "Не удалось получить текущую ветку.")

def get_status():
    return run_command("git status --porcelain", "Не удалось получить статус изменений.")

def generate_commit_message(status_output):
    if not status_output:
        return "No changes to commit"
    lines = status_output.splitlines()
    # Обновлённый словарь, включающий все возможные состояния файлов
    changes = {
        "A": "добавлен",
        "M": "изменён",
        "D": "удалён",
        "R": "переименован",
        "C": "скопирован",
        "U": "конфликт",
        "?": "новый файл (неотслеживаемый)",
        "!": "игнорированный файл"
    }
    summary = {}
    for line in lines:
        if len(line) >= 2:
            change_type = line[0]  # Первый символ — состояние файла
            if change_type in changes:
                summary.setdefault(changes[change_type], 0)
                summary[changes[change_type]] += 1
    if not summary:
        return "minor update"
    summary_str = ", ".join([f"{v} {k}" for k, v in summary.items()])
    return f"Update: {summary_str}"

def main():
    print("🔍 Проверка репозитория...")
    try:
        repo_root = run_command("git rev-parse --show-toplevel", "Вы не находитесь в Git-репозитории.")
    except SystemExit:
        return

    print(f"📁 Репозиторий: {repo_root}")

    current_branch = get_current_branch()
    print(f"🌿 Текущая ветка: {current_branch}")

    status_output = get_status()
    if not status_output:
        print("✅ Нет изменений для коммита.")
    else:
        print("\n📋 Статус изменений:")
        print(status_output)

        user_input = input("\n📝 Введите сообщение коммита (нажмите Enter для автогенерации): ").strip()

        if not user_input:
            commit_message = generate_commit_message(status_output)
            print(f"🔄 Сгенерированное сообщение: {commit_message}")
        else:
            commit_message = user_input

        print("\n🔄 Выполняю команды Git...")

        run_command("git add .", "Ошибка при выполнении 'git add .'")

        run_command(f'git commit -m "{commit_message}"', "Ошибка при выполнении 'git commit'")

        run_command("git push", "Ошибка при выполнении 'git push'")

        print("✅ Коммит и пуш успешно выполнены!")

    print("\nНажмите Enter, чтобы закрыть консоль...")
    input()

if __name__ == "__main__":
    main()
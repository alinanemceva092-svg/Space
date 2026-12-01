"""Пример расчета выполнения задач проекта."""

def completion(done: int, total: int) -> float:
    if total <= 0 or not 0 <= done <= total:
        raise ValueError("Invalid task count")
    return 100 * done / total

if __name__ == "__main__":
    print(f"Выполнено задач: {completion(2, 6):.1f}%")

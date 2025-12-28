#!/usr/bin/env python3
"""
scheduler.py
------------
Assigns resources to a list of tasks, ensuring that no two overlapping tasks
share the same resource. If a maximum number of resources K is given, the
program determines whether all tasks can be scheduled using at most K resources.

Algorithm:
    - Use backtracking to assign a resource ID to each task.
    - At each step, ensure no conflicting task shares the same resource.
    - If an assignment is found using ≤ K resources, return the assignment.
    - Otherwise, indicate failure.

Author: Jose Rodriguez
Date:   07/12/2025
"""

from typing import List, Tuple, Dict, Optional


Task = Tuple[int, int]  # (start, end)


def is_conflict(t1: Task, t2: Task) -> bool:
    """
    Return True if t1 and t2 overlap in time.
    """
    return not (t1[1] <= t2[0] or t2[1] <= t1[0])


def can_assign(task: Task, resource_id: int, assignment: Dict[int, int], tasks: List[Task]) -> bool:
    """
    Check if the task can be assigned to the given resource without overlap.
    """
    for other_index, other_resource in assignment.items():
        if other_resource == resource_id and is_conflict(task, tasks[other_index]):
            return False
    return True


def backtrack(
    tasks: List[Task],
    index: int,
    assignment: Dict[int, int],
    max_resources: int
) -> bool:
    """
    Try assigning a resource to each task using backtracking.

    Time Complexity: O(R^T), where R is max_resources and T is number of tasks.
    Space Complexity: O(T) recursion stack
    """
    if index == len(tasks):
        return True

    for resource_id in range(1, max_resources + 1):
        if can_assign(tasks[index], resource_id, assignment, tasks):
            assignment[index] = resource_id
            if backtrack(tasks, index + 1, assignment, max_resources):
                return True
            del assignment[index]

    return False


def schedule_tasks(tasks: List[Task], max_resources: int) -> Optional[Dict[int, int]]:
    """
    Attempt to schedule all tasks using at most `max_resources` resources.

    Returns a mapping from task index to resource ID, or None if not possible.
    """
    assignment: Dict[int, int] = {}

    if backtrack(tasks, 0, assignment, max_resources):
        return assignment
    return None


def test_case() -> None:
    """
    Run a sample test case.
    """
    tasks = [(1, 4), (2, 5), (6, 8), (4, 7), (9, 11)]
    max_resources = 3

    print("Tasks:")
    for i, (s, e) in enumerate(tasks):
        print(f"  Task {i}: Start={s}, End={e}")

    print(f"\nAttempting to schedule using at most {max_resources} resources...\n")
    result = schedule_tasks(tasks, max_resources)

    if result:
        print("Scheduling successful!\nTask Assignments:")
        for task_index in sorted(result):
            print(f"  Task {task_index}: Resource {result[task_index]}")
    else:
        print("Scheduling not possible with given number of resources.")


if __name__ == "__main__":
    test_case()

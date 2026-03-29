#!/usr/bin/env python3
"""Saga pattern — orchestrator with compensating transactions."""
import random, sys

class SagaStep:
    def __init__(self, name, fail_prob=0.1):
        self.name = name
        self.fail_prob = fail_prob
        self.executed = False
    def execute(self):
        if random.random() < self.fail_prob:
            print(f"  ✗ {self.name}: FAILED")
            return False
        self.executed = True
        print(f"  ✓ {self.name}: OK")
        return True
    def compensate(self):
        if self.executed:
            print(f"  ↩ {self.name}: compensated")
            self.executed = False

class Saga:
    def __init__(self, name, steps):
        self.name = name
        self.steps = steps
    def execute(self):
        print(f"\n=== Saga: {self.name} ===")
        completed = []
        for step in self.steps:
            if step.execute():
                completed.append(step)
            else:
                print(f"  Rolling back {len(completed)} steps...")
                for s in reversed(completed):
                    s.compensate()
                return False
        print(f"  ✓ Saga completed successfully!")
        return True

if __name__ == "__main__":
    sagas = [
        Saga("Order Processing", [
            SagaStep("Create Order", 0.05),
            SagaStep("Reserve Inventory", 0.15),
            SagaStep("Process Payment", 0.1),
            SagaStep("Ship Order", 0.1),
            SagaStep("Send Notification", 0.02),
        ]),
        Saga("Travel Booking", [
            SagaStep("Book Flight", 0.1),
            SagaStep("Book Hotel", 0.15),
            SagaStep("Book Car", 0.1),
            SagaStep("Charge Card", 0.08),
        ]),
    ]
    for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 3):
        for saga in sagas:
            saga.execute()

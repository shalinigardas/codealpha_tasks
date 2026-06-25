"""
dashboard.py

Enterprise Dashboard Summary
"""


class Dashboard:

    @staticmethod
    def display(kpi):

        print()

        print("=" * 70)

        print("EXECUTIVE DASHBOARD")

        print("=" * 70)

        print()

        for key, value in kpi.items():

            print(f"{key:<30}: {value}")

        print()

        print("=" * 70)
import argparse

def calculate_required_gpa(current_cgpa, credits_done, credits_left, target_cgpa):
    total_credits = credits_done + credits_left
    required_total_points = target_cgpa * total_credits
    current_points = current_cgpa * credits_done
    needed_points = required_total_points - current_points
    required_gpa = needed_points / credits_left
    return required_gpa

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CGPA Goal Analyzer CLI")
    parser.add_argument("--current_cgpa", type=float, required=True, help="Your current CGPA")
    parser.add_argument("--credits_done", type=int, required=True, help="Credits already completed")
    parser.add_argument("--credits_left", type=int, required=True, help="Credits remaining")
    parser.add_argument("--target_cgpa", type=float, required=True, help="Target CGPA you want to reach")

    args = parser.parse_args()

    req_gpa = calculate_required_gpa(args.current_cgpa, args.credits_done, args.credits_left, args.target_cgpa)

    print("\n🎯 CGPA Goal Analysis")
    print(f"Current CGPA: {args.current_cgpa}")
    print(f"Completed Credits: {args.credits_done}")
    print(f"Remaining Credits: {args.credits_left}")
    print(f"Target CGPA: {args.target_cgpa}")
    print(f"\n➡ You need to average at least {req_gpa:.2f} GPA in your remaining {args.credits_left} credits to reach your goal.\n")

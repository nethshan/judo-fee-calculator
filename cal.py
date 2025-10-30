class Athlete:
    # Weight categories upper limits
    WEIGHT_CATEGORIES = {
        "Heavyweight": float('inf'),  # Over 100 kg
        "Light-Heavyweight": 100,
        "Middleweight": 90,
        "Light-Middleweight": 81,
        "Lightweight": 73,
        "Flyweight": 66
    }

    TRAINING_PLAN_FEES = {
        "Beginner": 10000.00,       # per week
        "Intermediate": 12500.00,   # per week
        "Elite": 14000.00           # per week
    }

    PRIVATE_TUITION_FEE = 3786.00   # per hour
    COMPETITION_FEE = 8800.00       # per competition

    def __init__(self, name, training_plan, current_weight, comp_category, competitions, private_hours):
        self.name = name
        self.training_plan = training_plan
        self.current_weight = current_weight
        self.comp_category = comp_category
        self.competitions = competitions
        self.private_hours = private_hours

    def calculate_training_cost(self):
        # Monthly training fee = weekly fee * 4 weeks
        return self.TRAINING_PLAN_FEES[self.training_plan] * 4

    def calculate_competition_cost(self):
        if self.training_plan in ["Intermediate", "Elite"]:
            return self.competitions * self.COMPETITION_FEE
        else:
            return 0.0  # Beginner athletes can't enter competitions

    def calculate_private_tuition_cost(self):
        return self.private_hours * self.PRIVATE_TUITION_FEE

    def total_cost(self):
        return self.calculate_training_cost() + self.calculate_competition_cost() + self.calculate_private_tuition_cost()

    def compare_weight(self):
        limit = self.WEIGHT_CATEGORIES[self.comp_category]
        diff = self.current_weight - limit
        if self.comp_category == "Heavyweight":
            return f"Current weight is {self.current_weight} kg (Heavyweight has no upper limit)."
        elif diff > 0:
            return f"Current weight is {abs(diff):.2f} kg over the upper limit of {self.comp_category} ({limit} kg)."
        elif diff < 0:
            return f"Current weight is {abs(diff):.2f} kg under the upper limit of {self.comp_category} ({limit} kg)."
        else:
            return f"Current weight is exactly at the upper limit of {self.comp_category} ({limit} kg)."

def get_valid_input(prompt, valid_options=None, input_type=str, condition=None, error_msg="Invalid input, please try again."):
    while True:
        try:
            user_input = input_type(input(prompt))
            if valid_options and user_input not in valid_options:
                print(error_msg)
                continue
            if condition and not condition(user_input):
                print(error_msg)
                continue
            return user_input
        except ValueError:
            print(error_msg)

def main():
    print("Welcome to North Sussex Judo Training Fee Calculator\n")

    athletes = []

    while True:
        name = input("Enter athlete name: ").strip()
        training_plan = get_valid_input(
            "Enter training plan (Beginner, Intermediate, Elite): ",
            valid_options=["Beginner", "Intermediate", "Elite"],
            input_type=str,
            error_msg="Please enter one of: Beginner, Intermediate, Elite"
        )

        current_weight = get_valid_input(
            "Enter current weight in kg: ",
            input_type=float,
            condition=lambda w: w > 0,
            error_msg="Weight must be a positive number."
        )

        comp_category = get_valid_input(
            "Enter competition weight category (Heavyweight, Light-Heavyweight, Middleweight, Light-Middleweight, Lightweight, Flyweight): ",
            valid_options=["Heavyweight", "Light-Heavyweight", "Middleweight", "Light-Middleweight", "Lightweight", "Flyweight"],
            input_type=str,
            error_msg="Invalid category."
        )

        # Competitions only for Intermediate and Elite
        if training_plan in ["Intermediate", "Elite"]:
            competitions = get_valid_input(
                "Enter number of competitions entered this month: ",
                input_type=int,
                condition=lambda c: 0 <= c <= 10,
                error_msg="Competitions must be between 0 and 10."
            )
        else:
            competitions = 0

        private_hours = get_valid_input(
            "Enter number of hours private coaching (max 5 per week): ",
            input_type=float,
            condition=lambda h: 0 <= h <= 5 * 4,  # max 5 hours per week * 4 weeks
            error_msg="Private coaching hours must be between 0 and 20."
        )

        athlete = Athlete(name, training_plan, current_weight, comp_category, competitions, private_hours)
        athletes.append(athlete)

        # Output for this athlete
        print("\n--- Athlete Training Cost Summary ---")
        print(f"Athlete Name: {athlete.name}")
        print(f"Training Plan Cost: LKR {athlete.calculate_training_cost():,.2f}")
        print(f"Competition Cost: LKR {athlete.calculate_competition_cost():,.2f}")
        print(f"Private Coaching Cost: LKR {athlete.calculate_private_tuition_cost():,.2f}")
        print(f"Total Monthly Cost: LKR {athlete.total_cost():,.2f}")
        print(athlete.compare_weight())
        print("------------------------------------\n")

        cont = input("Register another athlete? (y/n): ").strip().lower()
        if cont != 'y':
            break

    print("Thank you for using North Sussex Judo Training Fee Calculator.")

if __name__ == "__main__":
    main()

# Created by: Vova M
# Date: December 8, 2026
# This program calculates the area of a triangle.


def calc_area(base, height):
    """Calculate and print the area of a triangle."""

    # Calculate the area
    area = 0.5 * base * height

    # Display the result
    print(f"The area of the triangle is: {area:.2f} cm^2")


def main():
    """Get input and check if it is valid."""

    # Get user input
    try:
        user_base = float(input("Enter base (cm): "))
        user_height = float(input("Enter height (cm): "))

        # Check if numbers are positive
        if user_base > 0 and user_height > 0:
            calc_area(user_base, user_height)
        else:
            print("Error: Base and height must be positive.")

    except ValueError:
        print("Error: Please enter numbers only.")


if __name__ == "__main__":
    main()

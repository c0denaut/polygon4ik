from polygone import PolygoneMonteKarlo

def main():
    polygone = PolygoneMonteKarlo()

    polygone.get_user_input()
    polygone.run_exp()
    math_expectation, variance = PolygoneMonteKarlo.exp_and_var(polygone.value)

    print(f"{math_expectation:.4f}")
    print(f"{variance:.6f}")


if __name__ == "__main__":
    main()
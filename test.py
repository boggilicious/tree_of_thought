"""Basic sanity test for the step graph pretty printer."""

from step import step


def test_pretty_print_basic_graph() -> None:
    root = step("Root task")
    gather = step("Gather facts")
    evaluate = step("Evaluate options")
    analyze = step("Analyze facts")
    decide = step("Decide approach")

    root.add_next(gather, evaluate)
    gather.add_next(analyze)
    evaluate.add_next(decide)

    print(root.pretty())

if __name__ == "__main__":
    test_pretty_print_basic_graph()
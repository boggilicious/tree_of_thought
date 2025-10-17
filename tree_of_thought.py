from typing import Optional

from utils import call_llm
from step import step

def tree(input_step: step, max_depth: int = 10, depth: int = 0) -> Optional[step]:
    """Expand a reasoning `step` into a tree of subsequent steps.

    Parameters:
    - input_step: the current step to expand
    - max_depth: maximum recursion depth (default 10)
    - depth: current recursion depth (used internally)

    Returns the input_step (possibly with children attached) or None when
    expansion stops because an <END> token was produced.
    """

    # stop expansion if an explicit end token is present
    if input_step.description.find("<END>") > -1:
        return None

    # stop expansion if we've reached the requested maximum depth
    if depth >= max_depth:
        print(f"Reached max depth ({max_depth}); not expanding step: {input_step.description}")
        return input_step

    prompt = f"""
You are a helpful software engineering assistant.
Given the following software issue description you have to provide a solution design.
Issue description: {input_step.software_issue}

Provide the next reasoning step to take in order to solve the issue.
Output only the next step as a concise sentence without any additional text.
If there are no further steps to take, output an <END>.
Do not reference prior steps. End early if possible.
Be precise and abstract. Do not add unnecessary steps.
Provide maximal 1 step, only if neccesary add alternative steps with a semicolon separated list.


Here are the prior steps taken (if any):
{input_step.prior_steps}

"""
    #print(prompt)
    response = call_llm([{"role": "user", "content": prompt}])

    text = response.choices[0].message.content  # typical chat-completions shape
    print(f"LLM response: {text}")

    if not text:
        print("LLM returned empty content; stopping expansion")
        return

    parts = [p.strip() for p in text.split(";") if p.strip()]
    if not parts:
        print("No actionable steps parsed from LLM output; stopping expansion")
        return

    new_steps = [step(desc, input_step.software_issue, input_step.prior_steps + "\n - " + desc) for desc in parts]
    print(new_steps)
    input_step.add_next_from_iterable(new_steps)

    for s in new_steps:
        # increase depth for recursive expansion
        tree(s, max_depth=max_depth, depth=depth + 1)
    
    return input_step


if __name__ == "__main__":
    initial_text = """
Setup a simple 3 tier Webservice architecture using Docker containers.
    """

    root = step("",initial_text, "")
    tree(root)

    print("\nResulting reasoning tree:\n")
    print(root.pretty())
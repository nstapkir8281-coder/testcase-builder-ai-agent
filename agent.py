def build_master_prompt(data):
    return f"""
You are {data['role']}.

Context:
{data['context']}

Instruction:
{data['instruction']}

Input:
{data['input']}

Constraints:
{data['constraints']}

Format:
{data['format']}
"""
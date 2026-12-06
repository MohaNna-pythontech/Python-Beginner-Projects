models = {
    "GPT": {
        "Company": "OpenAI",
        "version": "GPT -6.2 Sol",
        "type": "Closed-source",
        "capabilities": ["Text generation", "Coding", "Reasoning"],
        "input_cost": 2.00,
        "output_cost": 10.00,
        "latency": "Variable",
    },
    "Claude": {
        "Company": "Anthropic",
        "version": "Claude Sonnet 5.5",
        "type": "Closed-source",
        "capabilities": ["Text generation", "Coding", "Reasoning"],
        "input_cost": 2.00,
        "output_cost": 10.00,
        "latency": "Variable",
    },
    "Gemini": {
        "Company": "Google",
        "version": "Gemini 3.8 Flash",
        "type": "Closed-source",
        "capabilities": ["Text generation", "Image analysis", "Audio understanding"],
        "input_cost": 0.75,
        "output_cost": 3.75,
        "latency": "Variable",
    },
    "Llama": {
        "Company": "Meta",
        "version": "Llama 4 Scout",
        "type": "Open-weight",
        "capabilities": ["Text generation", "Coding", "Customization"],
        "input_cost": None,
        "output_cost": None,
        "latency": "Depends on hosting hardware",
    },
}


task_options = {
    "1": "Coding",
    "2": "Image analysis",
    "3": "Reasoning",
    "4": "Text generation",
}


task = input("Enter your choice:  ")
if task in task_options:
    selected_task = task_options[task]
    recommended_models = []
    for name, info in models.items():
        if selected_task in info["capabilities"]:
            recommended_models.append(name)
            print("\nRecommended Models:")
            for model in recommended_models:
                print("-", model)
else:
    print("Invalid task choice!")


def display_model(name, info):
    print("\n---", name, "---")
    print("Model:", name)
    print("Company:", info["Company"])
    print("Version:", info["version"])
    print("Type:", info["type"])
    print("capabilities:")
    for capability in info["capabilities"]:
        print("-", capability)
    print("Input cost:", info["input_cost"])
    print("Output cost:", info["output_cost"])
    print("Latency:", info["latency"])


print("Available Models:", ",".join(models.keys()))
first_model = input("Enter first model:")
second_model = input("Enter second model:")
if first_model in models and second_model in models:
    first_info = models[first_model]
    second_info = models[second_model]
    display_model(first_model, first_info)
    display_model(second_model, second_info)
else:
    print("Invalid model name!")

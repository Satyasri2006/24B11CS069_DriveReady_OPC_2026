import uuid

from langgraph.types import Command

from graph import graph


print("===================================")
print("       PET ZONE AI ASSISTANT")
print("===================================")


while True:

    # Receive customer message
    msg = input(
        "\nCustomer (or 'quit'): "
    ).strip()

    if msg.lower() == "quit":
        print("Pet Zone Assistant stopped.")
        break

    # Unique thread ID for each booking
    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }

    try:

        # Run the graph
        result = graph.invoke(
            {"message": msg},
            config
        )

        # Check if graph is waiting for approval
        if "__interrupt__" in result:

            booking = (
                result["__interrupt__"][0]
                .value["booking"]
            )

            print("\n===================================")
            print("       OWNER APPROVAL REQUIRED")
            print("===================================")

            for key, value in booking.items():
                print(f"{key}: {value}")

            answer = input(
                "\nApprove this booking? (yes/no): "
            ).strip().lower()

            # Resume the paused graph
            result = graph.invoke(
                Command(resume=answer),
                config
            )

        # Display final response
        print("\nPet Zone Assistant:")
        print(result["reply"])

    except Exception as e:

        print("\nPet Zone Assistant:")
        print(
            "Sorry, I couldn't process your request."
        )

        print(
            "Please provide all required booking details."
        )

        print("Error:", e)

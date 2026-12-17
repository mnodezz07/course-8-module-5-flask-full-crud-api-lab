
from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated data
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}


# In-memory "database"
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]


# POST: Create a new event
@app.route("/events", methods=["POST"])
def create_event():

    # Task 2: Get JSON input
    data = request.get_json()

    # Task 3: Validate and process input
    if not data or "title" not in data or not isinstance(data["title"], str) or not data["title"].strip():
        return jsonify({"error": "Title is required"}), 400

    # Generate a new ID
    new_id = max([event.id for event in events], default=0) + 1

    # Create a new event
    new_event = Event(new_id, data["title"].strip())

    # Add event to the list
    events.append(new_event)

    # Task 4: Return result
    return jsonify(new_event.to_dict()), 201


# PATCH: Update the title of an existing event
@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):

    # Task 2: Get JSON input
    data = request.get_json()

    # Task 3: Loop through events
    for event in events:
        if event.id == event_id:

            if not data or "title" not in data or not isinstance(data["title"], str) or not data["title"].strip():
                return jsonify({"error": "Title is required"}), 400

            # Update event title
            event.title = data["title"].strip()

            # Task 4: Return updated event
            return jsonify(event.to_dict()), 200

    # Event not found
    return jsonify({"error": "Event not found"}), 404


# DELETE: Remove an event from the list
@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):

    # Task 2: Design and develop the code

    # Task 3: Loop through events
    for event in events:
        if event.id == event_id:

            # Remove event
            events.remove(event)

            # Task 4: Return result
            return jsonify({
                "message": "Event deleted successfully",
                "event": event.to_dict()
            }), 200

    # Event not found
    return jsonify({"error": "Event not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)

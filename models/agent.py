from datetime import datetime


class Agent:

    def __init__(
        self,
        agent_id: str,
        first_name: str,
        last_name: str,
        email: str,
        phone: str,
        created_at: str = None,
    ):
        self.agent_id = agent_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone = phone
        self.created_at = created_at or datetime.now().isoformat()

    @property
    def full_name(self) -> str:
        """Returns full name of the agent."""
        return f"{self.first_name} {self.last_name}"

    def to_dict(self) -> dict:
        """Serializes the Agent object to a dictionary for JSON storage."""
        return {
            "agent_id": self.agent_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email": self.email,
            "phone": self.phone,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Agent":
        """Deserializes a dictionary into an Agent object."""
        return cls(
            agent_id=data["agent_id"],
            first_name=data["first_name"],
            last_name=data["last_name"],
            email=data["email"],
            phone=data["phone"],
            created_at=data.get("created_at"),
        )

    def __repr__(self) -> str:
        return f"Agent(id={self.agent_id}, name={self.full_name})"

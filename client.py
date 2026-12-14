class Client:
    def __init__(self, client_id, full_name, mobile, service, priority="normal",
                 request_time=None, status="pending", assigned_desk="Reception"):
        self.client_id = str(client_id)
        self.full_name = full_name
        self.mobile = mobile
        self.service = service
        self.priority = priority.lower()
        self.request_time = request_time
        self.status = status.lower()
        self.assigned_desk = assigned_desk
        self.completed_time = None

    def to_dict(self):
        return {
            "client_id": self.client_id, "full_name": self.full_name,
            "mobile": self.mobile, "service": self.service,
            "priority": self.priority, "request_time": self.request_time,
            "status": self.status, "assigned_desk": self.assigned_desk,
            "completed_time": self.completed_time
        }

    @classmethod
    def from_dict(cls, data):
        obj = cls(data["client_id"], data["full_name"], data["mobile"],
                  data["service"], data.get("priority", "normal"),
                  data.get("request_time"), data.get("status", "pending"),
                  data.get("assigned_desk", "Reception"))
        obj.completed_time = data.get("completed_time")
        return obj

    def __str__(self):
        return (f"{self.client_id:<8} {self.full_name:<22} {self.service:<24} "
                f"{self.priority:<12} {self.status:<12} {self.assigned_desk}")

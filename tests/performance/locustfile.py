from locust import HttpUser, task, between


class Secretaire(HttpUser):
    wait_time = between(1, 2)

    def on_start(self):
        self.client.post("/showSummary", data={"email": "john@simplylift.co"})

    @task(3)
    def voir_competitions(self):
        self.client.post("/showSummary", data={"email": "john@simplylift.co"})

    @task(2)
    def voir_points(self):
        self.client.get("/points")

    @task(1)
    def reserver(self):
        self.client.post("/purchasePlaces", data={"club": "Simply Lift", "competition": "Spring Festival", "places": "1"})
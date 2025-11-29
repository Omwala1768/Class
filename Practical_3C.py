player_name = "Cristiano Ronaldo"
goals_scored = 960
assist_points = 230

class FootballStats:
    def __init__(self, goals, assists):
        self.goals = goals
        self.assists = assists

    def total_contribution(self):
        return self.goals + self.assists

    def performance_rating(self):
        rating = (self.goals * 4) + (self.assists * 2)

        if rating >= 1000:
            return "World-Class Performance"
        elif rating >= 700:
            return "Excellent Performance"
        elif rating >= 300:
            return "Average Performance"
        else :
            return "Weak Performance" 


player = FootballStats(goals_scored, assist_points)

print("Player:", player_name)
print("Total Goal Contribution:", player.total_contribution())
print("Performance Rating:", player.performance_rating())

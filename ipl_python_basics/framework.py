"""A small educational framework for teaching Python basics with IPL cricket data."""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class Player:
    """Represents one IPL player with simple stats."""

    name: str
    team: str
    runs: int = 0
    balls: int = 0

    def strike_rate(self) -> float:
        """Return strike rate while safely handling zero balls."""
        if self.balls == 0:
            return 0.0
        return round((self.runs / self.balls) * 100, 2)


@dataclass
class Team:
    """Represents an IPL team and basic methods to aggregate stats."""

    name: str
    players: List[Player] = field(default_factory=list)

    def add_player(self, player: Player) -> None:
        """Add a player to the team list."""
        self.players.append(player)

    def total_runs(self) -> int:
        """Total runs scored by all players in this team."""
        return sum(player.runs for player in self.players)

    def top_scorer(self) -> Player | None:
        """Return the player with maximum runs, or None for empty team."""
        if not self.players:
            return None
        return max(self.players, key=lambda player: player.runs)


class IPLBasicsFramework:
    """A tiny helper class to demonstrate lists, dicts, loops, and functions."""

    def __init__(self) -> None:
        # Dictionary: key = team name, value = Team object
        self.teams: Dict[str, Team] = {}

    def register_team(self, team_name: str) -> Team:
        """Create and store a team if it does not already exist."""
        if team_name not in self.teams:
            self.teams[team_name] = Team(name=team_name)
        return self.teams[team_name]

    def add_player_stats(
        self,
        team_name: str,
        player_name: str,
        runs: int,
        balls: int,
    ) -> Player:
        """Create a player object and attach it to a team."""
        team = self.register_team(team_name)
        player = Player(name=player_name, team=team_name, runs=runs, balls=balls)
        team.add_player(player)
        return player

    def points_table_view(self) -> List[Dict[str, int]]:
        """Return team totals in descending order by runs.

        Note: This is a teaching view, not the official IPL points table.
        """
        table = []
        for team in self.teams.values():
            table.append({"team": team.name, "runs": team.total_runs()})

        # Sort list of dictionaries by `runs` descending
        table.sort(key=lambda row: row["runs"], reverse=True)
        return table

    def summary(self) -> str:
        """Create a human-readable summary of team and player highlights."""
        lines: List[str] = []

        for row in self.points_table_view():
            team = self.teams[row["team"]]
            top_player = team.top_scorer()

            if top_player is None:
                lines.append(f"{team.name}: no players yet")
                continue

            lines.append(
                f"{team.name} -> total runs: {team.total_runs()}, "
                f"top scorer: {top_player.name} ({top_player.runs} runs, "
                f"SR {top_player.strike_rate()})"
            )

        return "\n".join(lines)

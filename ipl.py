import pandas as pd
import numpy as np

ipl_matches = "https://docs.google.com/spreadsheets/d/e/2PACX-1vRy2DUdUbaKx_Co9F0FSnIlyS-8kp4aKv_I0-qzNeghiZHAI_hw94gKG22XTxNJHMFnFVKsO4xWOdIs/pub?gid=1655759976&single=true&output=csv"
matches = pd.read_csv(ipl_matches)

print(matches.head())

def teamsAPI():
    teams= list(set(list(matches['Team1'])+list(matches['Team2'])))
    team_dict={
        'teams':teams
    }
    return team_dict

def teamVteamAPI(team1, team2):
    valid_teams=list(set(list(matches['Team1'])+list(matches['Team2'])))
    if team1 in valid_teams and team2 in valid_teams:


        temp_df = matches[
            ((matches['Team1'] == team1) & (matches['Team2'] == team2)) |
            ((matches['Team1'] == team2) & (matches['Team2'] == team1))
        ]

        total_matches = int(temp_df.shape[0])
        team1_wins = int(temp_df['WinningTeam'].value_counts().get(team1, 0))
        team2_wins = int(temp_df['WinningTeam'].value_counts().get(team2, 0))
        draws = int(total_matches - (team1_wins + team2_wins))

        response = {
            'total_matches': total_matches,
            team1: team1_wins,
            team2: team2_wins,
            'draws': draws
        }
        return response
    else:
        return  {'message':'invalid team name'}

 
    
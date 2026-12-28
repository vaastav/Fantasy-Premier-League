from getters import *
from parsers import *

def main():
    data = get_data()
    season_code = get_current_season_code_mid()
    parse_top_players(data, f'data/{season_code}')

if __name__ == '__main__':
    main()

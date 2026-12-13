from database.DB_connect import DBConnect
from model.salary import Salary
from model.team import Team

class DAO:
    @staticmethod
    def get_teams(anno):
        cnx = DBConnect.get_connection()

        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT id, year, team_code, name
                    FROM team
                    WHERE team.year = %s"""

        try:
            cursor.execute(query, (anno,))

            for row in cursor:
                team = Team(
                    id=row["id"],
                    year=row["year"],
                    team_code=row["team_code"],
                    name=row["name"],
                    )
                result.append(team)
        except Exception as e:
                print(f"Errore durante la query get_teams: {e}")
                result = None
        finally:
            cursor.close()
            cnx.close()
        return result


    @staticmethod
    def get_salaries(anno):
        cnx = DBConnect.get_connection()

        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT year, team_id, SUM(salary) as totale 
                    FROM salary
                    WHERE year = %s
                    GROUP BY year, team_id"""

        try:
            cursor.execute(query, (anno,))

            for row in cursor:
                salary = Salary(
                    year=row["year"],
                    team_id=row["team_id"],
                    totale=row["totale"]
                    )
                result.append(salary)
        except Exception as e:
                print(f"Errore durante la query get_salaries: {e}")
                result = None
        finally:
            cursor.close()
            cnx.close()
        return result


    @staticmethod
    def get_years():
        cnx = DBConnect.get_connection()

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        result = []
        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT DISTINCT year
                    FROM team
                    WHERE year >= 1980
                    ORDER BY year"""

        try:
            cursor.execute(query)
            for row in cursor:
                if row["year"] is not None:
                    result.append(row["year"])
        except Exception as e:
            print(f"Errore durante la query get_years: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()
        return result


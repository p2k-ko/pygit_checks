from pathlib import Path
from typer import Typer
from git import Repo
from rich import print
app = Typer()

@app.command()
def start():
    pass

@app.command()
def stop():
    pass

@app.command()
def validate():
    repo = Repo(Path("."))
    print(repo.active_branch)  # Welches ist der aktuelle branch
    print(repo.branches)       # Welche branches existieren aktuell -> Leere Liste aktuell noch keine Commits
    print(repo.is_dirty())     # Zeigt an ob es noch nicht committeded Änderungen gibt    
    print(not repo.bare)       # Das Repo kann bare sein / Leeres Repo

    print(repo.blame(rev=repo.head, file="README.md"))
    print(repo.refs)
    
    
    print(repo.heads)
    print(repo.heads.main.commit)  # Zugriff auf die Commit-SHA !!!!

    ref_logs = repo.heads.main.log()
    ref_logs.reverse()
    print(ref_logs)

    print(repo.remotes)     # Liste aller Remotes
    print(repo.remotes[0].url)

def main():
    app()

if __name__ == "__main__":
    main()
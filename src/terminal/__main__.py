# import typer
# from rich import print

# app = typer.Typer()

# @app.command()
# def hello(name: str):
#     print(f"Hello {name}")

# @app.command()
# def goodbye(name: str, formal: bool = False):
#     """"
#     Hello, thank you for using me
#     """
#     if formal:
#         print(f"[bold red]Good day[/bold red] {name}, have an amazing time here!")
#     else:
#         print(f"Hello {name}")
#         raise typer.Exit()


# if __name__ == "__main__":
#     app()

import typer

existing_usernames = ["rick", "morty"]


def maybe_create_user(username: str):
    if username in existing_usernames:
        print("The user already exists")
        raise typer.Exit(code=2) # code 0 means there was no error
    else:
        print(f"User created: {username}")


def send_new_user_notification(username: str):
    # Somehow send a notification here for the new user, maybe an email
    print(f"Notification sent for new user: {username}")


app = typer.Typer()


@app.command()
def main(username: str):
    maybe_create_user(username=username)
    send_new_user_notification(username=username)


if __name__ == "__main__":
    app()
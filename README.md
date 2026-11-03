# auction-marketplace-django
Django-based marketplace for direct sales and online auctions

## Development setup

Use CPython 3.14.10. Django 6.1.2 supports the Python 3.14 series. Pillow is included for product image handling.

On Windows, create and activate a virtual environment, then install the pinned dependencies:

```powershell
py -3.14 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

In Git Bash, activate the same environment with:

```bash
source venv/Scripts/activate
```

## Django administration

With the virtual environment active, apply the migrations before creating an
administrator account:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

Enter a username, a unique email address, and a password when prompted. The
password is not displayed while typing. The account is stored in your local
database; each developer creates their own account.

Start the development server:

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/admin/` and sign in with the account you created.
Stop the server with `Ctrl+C`. The local `db.sqlite3` file is ignored by Git;
do not add administrator credentials to the repository.

## Project documentation

- [Project scope and requirements](docs/project-scope.md)
- [Application architecture and business rules](docs/architecture.md)
- [Data model specification and ERD](docs/data-model.md)
- [Direct purchase process](docs/processes/direct-purchase.md)
- [Auction bidding process](docs/processes/place-bid.md)
- [Auction finalization and winner selection](docs/processes/finalize-auction.md)

## App layout

All local Django apps live inside the `Apps` Python package.
Project configuration remains in `config`.

Python imports use package paths such as `Apps.catalog`.
Django app labels remain unchanged, such as `catalog`.

## Shared timestamp model

Import the abstract base with:
```python
from Apps.core.models import TimeStampedModel
```

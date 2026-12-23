
from supabase import Client, create_client

from app.core.config import settings


def get_supabase_client() -> Client:
    if not settings.SUPABASE_URL or not settings.SUPABASE_ANON_KEY:
        raise RuntimeError("Supabase credentials are missing.")

    return create_client(
        settings.SUPABASE_URL,
        settings.SUPABASE_ANON_KEY
    )


def get_user_supabase_client(access_token: str) -> Client:
    """
    Creates a Supabase client scoped to an authenticated user.
    RLS policies enforce the user's database permissions.
    """

    client = get_supabase_client()
    client.postgrest.auth(access_token)

    return client


# Used for Supabase Auth token verification.
supabase = get_supabase_client()


-- ============================================
-- LIFE OS - Initial Database Schema
-- Migration: 001
-- ============================================

create extension if not exists pgcrypto;

-- 1. User profiles
create table public.profiles (
    id uuid primary key references auth.users(id) on delete cascade,
    display_name text,
    timezone text not null default 'Asia/Kolkata',
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now()
);

-- 2. Registered devices
create table public.devices (
    id uuid primary key default gen_random_uuid(),
    user_id uuid not null references public.profiles(id) on delete cascade,
    device_name text not null,
    device_type text not null check (device_type in ('windows', 'android', 'ios', 'other')),
    device_status text not null default 'active'
        check (device_status in ('active', 'inactive', 'revoked')),
    last_seen_at timestamptz,
    created_at timestamptz not null default now()
);

-- 3. Conversations
create table public.conversations (
    id uuid primary key default gen_random_uuid(),
    user_id uuid not null references public.profiles(id) on delete cascade,
    title text,
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now()
);

-- 4. Messages
create table public.messages (
    id uuid primary key default gen_random_uuid(),
    conversation_id uuid not null references public.conversations(id) on delete cascade,
    user_id uuid not null references public.profiles(id) on delete cascade,
    role text not null check (role in ('user', 'assistant', 'system', 'tool')),
    content text not null,
    created_at timestamptz not null default now()
);

-- 5. Persistent memories
create table public.memories (
    id uuid primary key default gen_random_uuid(),
    user_id uuid not null references public.profiles(id) on delete cascade,
    memory_type text not null,
    content text not null,
    importance smallint not null default 3
        check (importance between 1 and 5),
    source text,
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now()
);

-- 6. Tasks
create table public.tasks (
    id uuid primary key default gen_random_uuid(),
    user_id uuid not null references public.profiles(id) on delete cascade,
    title text not null,
    description text,
    status text not null default 'pending'
        check (status in ('pending', 'in_progress', 'completed', 'cancelled')),
    priority smallint not null default 3
        check (priority between 1 and 5),
    due_at timestamptz,
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now()
);

-- Indexes
create index devices_user_id_idx on public.devices(user_id);
create index conversations_user_id_idx on public.conversations(user_id);
create index messages_conversation_id_idx on public.messages(conversation_id);
create index memories_user_id_idx on public.memories(user_id);
create index tasks_user_id_status_idx on public.tasks(user_id, status);

-- Enable Row Level Security
alter table public.profiles enable row level security;
alter table public.devices enable row level security;
alter table public.conversations enable row level security;
alter table public.messages enable row level security;
alter table public.memories enable row level security;
alter table public.tasks enable row level security;

-- Profile policies
create policy "Users can view own profile"
on public.profiles for select
using (auth.uid() = id);

create policy "Users can update own profile"
on public.profiles for update
using (auth.uid() = id)
with check (auth.uid() = id);

-- Device policies
create policy "Users can manage own devices"
on public.devices for all
using (auth.uid() = user_id)
with check (auth.uid() = user_id);

-- Conversation policies
create policy "Users can manage own conversations"
on public.conversations for all
using (auth.uid() = user_id)
with check (auth.uid() = user_id);

-- Message policies
create policy "Users can manage own messages"
on public.messages for all
using (auth.uid() = user_id)
with check (
    auth.uid() = user_id
    and exists (
        select 1
        from public.conversations c
        where c.id = conversation_id
          and c.user_id = auth.uid()
    )
);

-- Memory policies
create policy "Users can manage own memories"
on public.memories for all
using (auth.uid() = user_id)
with check (auth.uid() = user_id);

-- Task policies
create policy "Users can manage own tasks"
on public.tasks for all
using (auth.uid() = user_id)
with check (auth.uid() = user_id);

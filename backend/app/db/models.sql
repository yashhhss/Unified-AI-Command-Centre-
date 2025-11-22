CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE IF NOT EXISTS users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  phone_number TEXT UNIQUE NOT NULL,
  name TEXT,
  role TEXT CHECK (role IN ('maid','employer','admin')) DEFAULT 'maid',
  language_pref TEXT,
  segment_tags TEXT[],
  onboarding_status TEXT,
  last_seen TIMESTAMP,
  created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS templates (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  language TEXT NOT NULL,
  channel TEXT NOT NULL,
  body_text TEXT,
  body_ssml TEXT,
  variables TEXT[],
  updated_at TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS workflows (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  trigger_type TEXT,
  steps JSONB,
  retry_policy JSONB,
  active BOOLEAN DEFAULT true,
  created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS workflow_instances (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  workflow_id UUID REFERENCES workflows(id),
  user_id UUID REFERENCES users(id),
  current_step INT DEFAULT 0,
  state TEXT,
  started_at TIMESTAMP DEFAULT now(),
  updated_at TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS notifications (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id),
  workflow_instance_id UUID REFERENCES workflow_instances(id),
  channel TEXT,
  payload JSONB,
  status TEXT,
  provider_message_id TEXT,
  attempts INT DEFAULT 0,
  created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS conversations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id),
  direction TEXT CHECK (direction IN ('inbound','outbound')),
  channel TEXT,
  text TEXT,
  audio_url TEXT,
  language TEXT,
  intent TEXT,
  sentiment TEXT,
  created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS intents (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT,
  description TEXT,
  sample_utterances JSONB
);

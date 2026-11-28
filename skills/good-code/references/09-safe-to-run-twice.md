# 9. Safe to run twice

Retries, double clicks and concurrent runs do no harm. A crash halfway leaves things clean.

## While writing

**1. Assume every job, webhook and form submit arrives more than once.** Providers redeliver webhooks they aren't sure you received; queues retry; people double-click. Record each event's unique id (or use an idempotency key, or a unique constraint) and make a repeat a no-op.

*Flag* — a retried job sends the welcome email twice:
```ruby
def perform(member_id)
  MemberMailer.welcome(member_id).deliver_now
end
```

*Write instead* — a unique record claims the work, so a repeat finds it and stops:
```ruby
def perform(member_id)
  sent = WelcomeEmail.create_or_find_by!(member_id: member_id)
  return unless sent.previously_new_record?
  MemberMailer.welcome(member_id).deliver_now
end
```

**2. Record "done" only after it happened.** Flag marking a job complete before the work, or making an external call inside a transaction that might roll back.

**3. Crashes halfway leave clean data.** Use a transaction, or steps that can resume. Flag two writes that must both happen with nothing tying them together.

**4. Timeouts cover the whole operation**, not just the first byte. Flag an external call with no timeout.

## When reviewing

- If this runs twice, does anything happen twice that shouldn't (a charge, an email, a duplicate)?
- What if two run at the same moment? Is there a lock, a unique constraint or an idempotency key?
- If it crashes halfway, is the data clean? Is "done" recorded only once it happened?
- What if the external call succeeds but the response is lost?
- Can work be stopped, and do leases, slots and temp files get cleaned up?

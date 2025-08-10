import time
from sqlalchemy.orm import Session
from db.database import SessionLocal
from db.schemas import RawEmail, ProcessedSignal
from services.signal_utils import get_domain_reputation, calculate_entropy, is_spoofed

def process_new_signals():
    print(" Background signal processor started...")
    while True:
        db: Session = SessionLocal()

        try:
            # Fetch raw emails
            raw_emails = db.query(RawEmail).all()

            # Get processed email IDs
            processed_ids = set(s.email_id for s in db.query(ProcessedSignal.email_id).all())

            # Filter new emails
            new_emails = [e for e in raw_emails if e.id not in processed_ids]

            for email in new_emails:
                links = email.links or []

                if not links:
                    print(f"⚠️ Skipping email {email.id} - no links")
                    continue

                try:
                    sender_domain = email.sender.split('@')[-1]
                    domain_reputation = get_domain_reputation(sender_domain)
                    entropy = sum(calculate_entropy([link]) for link in links) / len(links)
                    spoofed = is_spoofed(email.sender, links)

                    signal = ProcessedSignal(
                        email_id=email.id,
                        domain_reputation=domain_reputation,
                        url_entropy=round(entropy, 2),
                        is_spoofed=spoofed
                    )
                    db.add(signal)
                    db.commit()

                    print(f" Processed email ID {email.id} | rep={domain_reputation}, spoofed={spoofed}, entropy={round(entropy, 2)}")

                except Exception as inner_error:
                    print(f" Error processing email {email.id}: {inner_error}")
                    db.rollback()

        except Exception as outer_error:
            print(f" Critical error in background job: {outer_error}")

        finally:
            db.close()

        time.sleep(10)

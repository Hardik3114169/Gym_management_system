from datetime import (

    date,

    timedelta
)

from models.member import Member

from models.notification import (
    Notification
)


def check_membership_expiry(db):

    today = date.today()

    warning_date = today + timedelta(days=3)

    members = db.query(Member).all()


    for member in members:

        if (
            member.membership_end_date
            <= warning_date
        ):

            notification_message = (

                f"{member.name}'s membership "
                f"expires on "
                f"{member.membership_end_date}"
            )

            # Prevent duplicate notification

            existing_notification = db.query(
                Notification
            ).filter(
                Notification.message ==
                notification_message
            ).first()

            if not existing_notification:

                notification = Notification(

                    message=notification_message
                )

                db.add(notification)

    db.commit()
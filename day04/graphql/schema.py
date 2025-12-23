import strawberry
from email_service import send_email

@strawberry.type
class EmailResponse:
    success: bool
    message: str

@strawberry.type
class Mutation:

    @strawberry.mutation
    def send_email(self, to: str, subject: str, body: str) -> EmailResponse:
        status = send_email(to, subject, body)
        if status:
            return EmailResponse(
                success=True,
                message="Email sent successfully"
            )
        return EmailResponse(
            success=False,
            message="Failed to send email"
        )

schema = strawberry.Schema(mutation=Mutation)

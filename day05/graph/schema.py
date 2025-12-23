import strawberry
from typing import List

@strawberry.type
class Post:
    id: int
    title: str

@strawberry.type
class User:
    id: int
    name: str
    posts: List[Post]

@strawberry.type
class Query:
    @strawberry.field
    def users(self) -> List[User]:
        return [
            User(
                id=1,
                name="Manoj",
                posts=[Post(id=1, title="GraphQL Intro")]
            )
        ]

schema = strawberry.Schema(query=Query)

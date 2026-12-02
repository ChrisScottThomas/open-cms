import re

from app.models.user import User
from app.models.case import Case
from app.extensions import db
from app.models.case_interaction import CaseInteraction
from app.services.case_service import CaseService

def create_case(identifier="SOTS-0001", **fields):
    user = User.query.first()
    case = Case(identifier=identifier, user_id=user.id, **fields)
    db.session.add(case)
    db.session.commit()
    return case

def csrf_token(client, path="/login"):
    response = client.get(path)
    match = re.search(r'name="csrf-token" content="([^"]+)"', response.get_data(as_text=True))
    assert match, response.get_data(as_text=True)
    return match.group(1)

def can_edit_interaction_note_and_outcome() -> None:
    # Arrange

    case_id=1
    interaction_id=9000

    interaction = CaseInteraction(
        id=interaction_id,
        case_id=case_id,
        user_id=1,
        note_content="Test interaction note",
        outcome="Successful",
        location_w3w="table.chair.lamp",
        location_lat=53.4808,
        location_lng=-2.2426,
        draft=True,
    )

    db.session.add(interaction)
    db.session.commit()


    # Act
    CaseService.get_interactions_for_case(case_id)
    CaseService.edit_interaction_note(interaction)

    #Assert
    assert response.status_code == 200









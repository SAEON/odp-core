from enum import Enum


class DBEnum(str, Enum):
    def __str__(self) -> str:
        return str(self.value)

    def __repr__(self):
        return repr(self.value)


class SchemaType(DBEnum):
    metadata = 'metadata'
    tag = 'tag'
    vocabulary = 'vocabulary'
    keyword = 'keyword'


class ScopeType(DBEnum):
    odp = 'odp'
    oauth = 'oauth'
    client = 'client'


class TagType(DBEnum):
    collection = 'collection'
    record = 'record'


class TagCardinality(DBEnum):
    one = 'one'  # one tag instance per object
    user = 'user'  # one tag instance per user per object
    multi = 'multi'  # multiple tag instances per user per object


class AuditCommand(DBEnum):
    insert = 'insert'
    update = 'update'
    delete = 'delete'


class IdentityCommand(DBEnum):
    # operations performed by the user
    signup = 'signup'
    login = 'login'
    verify_email = 'verify_email'
    change_password = 'change_password'
    # operations performed by an admin/system
    create = 'create'
    edit = 'edit'
    delete = 'delete'


class SubmissionStatus(DBEnum):
    in_progress = 'in_progress'
    submitted = 'submitted'
    accepted = 'accepted'


class UploadJobStatus(DBEnum):
    pending = 'pending'
    syncing = 'syncing'
    uploaded = 'uploaded'
    failed = 'failed'


class UploadTargetRepo(DBEnum):
    SAEON_REPO = 'SAEON_REPO'
    MIMS_REPO = 'MIMS_REPO'

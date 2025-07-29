from dependency_injector import containers, providers
from orchestration_api.infrastructure.db.redis_client import RedisClient
from orchestration_api.infrastructure.repositories import JsonServerTransactionRepository
from orchestration_api.infrastructure.repositories import JsonServerReceivableRepository
from orchestration_api.infrastructure.http import JsonServerClient
from orchestration_api.infrastructure.http import IdGenerator
from orchestration_api.application.use_cases import CreateTransaction
from orchestration_api.application.use_cases import ListTransactions

class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(modules=["orchestration_api.infrastructure.api.routes"])
    config = providers.Configuration()

    redis_client = providers.Singleton(RedisClient)

    json_server_client = providers.Singleton(
        JsonServerClient,
        base_url=config.json_server.base_url
    )

    transaction_repository = providers.Factory(
        JsonServerTransactionRepository,
        client=json_server_client
    )

    receivable_repository = providers.Factory(
        JsonServerReceivableRepository,
        client=json_server_client
    )

    id_generator = providers.Factory(
        IdGenerator,
        base_url=config.numerator_api_url
    )

    create_transaction_use_case = providers.Factory(
        CreateTransaction,
        transaction_repo=transaction_repository,
        receivable_repo=receivable_repository,
        id_generator=id_generator
    )

    list_transactions_use_case = providers.Factory(
        ListTransactions,
        transaction_repository=transaction_repository
    )
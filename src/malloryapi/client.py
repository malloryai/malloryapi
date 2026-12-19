"""Main client classes for the Mallory API."""

from __future__ import annotations

from typing import Any

import httpx

from malloryapi._http import (
    DEFAULT_BASE_URL,
    DEFAULT_TIMEOUT,
    AsyncHttpClient,
    SyncHttpClient,
)
from malloryapi.resources.assets import Assets, AsyncAssets
from malloryapi.resources.attack_patterns import (
    AsyncAttackPatterns,
    AttackPatterns,
)
from malloryapi.resources.breaches import AsyncBreaches, Breaches
from malloryapi.resources.content_chunks import (
    AsyncContentChunks,
    ContentChunks,
)
from malloryapi.resources.defense_patterns import AsyncDefensePatterns, DefensePatterns
from malloryapi.resources.detections import AsyncDetections, Detections
from malloryapi.resources.distro_packages import AsyncDistroPackages, DistroPackages
from malloryapi.resources.exploitations import (
    AsyncExploitations,
    Exploitations,
)
from malloryapi.resources.exploits import AsyncExploits, Exploits
from malloryapi.resources.exports import AsyncExports, Exports
from malloryapi.resources.extensions import (
    AsyncExtensions,
    Extensions,
)
from malloryapi.resources.finding_definitions import (
    AsyncFindingDefinitions,
    FindingDefinitions,
)
from malloryapi.resources.findings import AsyncFindings, Findings
from malloryapi.resources.geographies import (
    AsyncGeographies,
    Geographies,
)
from malloryapi.resources.industries import AsyncIndustries, Industries
from malloryapi.resources.ingest_files import AsyncIngestFiles, IngestFiles
from malloryapi.resources.integrations import (
    AsyncIntegrations,
    Integrations,
)
from malloryapi.resources.issues import AsyncIssues, Issues
from malloryapi.resources.malware import AsyncMalware, Malware
from malloryapi.resources.malware_samples import (
    AsyncMalwareSampleAnalyses,
    AsyncMalwareSampleReports,
    AsyncMalwareSamples,
    MalwareSampleAnalyses,
    MalwareSampleReports,
    MalwareSamples,
)
from malloryapi.resources.mentions import AsyncMentions, Mentions
from malloryapi.resources.observables import AsyncObservables, Observables
from malloryapi.resources.opinions import AsyncOpinions, Opinions
from malloryapi.resources.organizations import (
    AsyncOrganizations,
    Organizations,
)
from malloryapi.resources.packages import AsyncPackages, Packages
from malloryapi.resources.products import AsyncProducts, Products
from malloryapi.resources.profiles import AsyncProfiles, Profiles
from malloryapi.resources.references import (
    AsyncReferences,
    References,
)
from malloryapi.resources.saved_searches import AsyncSavedSearches, SavedSearches
from malloryapi.resources.schedules import AsyncSchedules, Schedules
from malloryapi.resources.search import AsyncSearch, Search
from malloryapi.resources.selection import AsyncSelection, Selection
from malloryapi.resources.sightings import AsyncSightings, Sightings
from malloryapi.resources.sources import AsyncSources, Sources
from malloryapi.resources.stories import AsyncStories, Stories
from malloryapi.resources.technology_product_advisories import (
    AsyncTechnologyProductAdvisories,
    TechnologyProductAdvisories,
)
from malloryapi.resources.tenants import AsyncTenants, Tenants
from malloryapi.resources.threat_actors import (
    AsyncThreatActors,
    ThreatActors,
)
from malloryapi.resources.user import AsyncUser, User
from malloryapi.resources.vulnerabilities import (
    AsyncVulnerabilities,
    Vulnerabilities,
)
from malloryapi.resources.vulnerable_configurations import (
    AsyncVtpcs,
    AsyncVulnerableConfigurations,
    Vtpcs,
    VulnerableConfigurations,
)
from malloryapi.resources.weaknesses import (
    AsyncWeaknesses,
    Weaknesses,
)
from malloryapi.resources.workspaces import AsyncWorkspaces, Workspaces


class MalloryApi:
    """Synchronous client for the Mallory threat intelligence API.

    Usage::

        from malloryapi import MalloryApi

        client = MalloryApi(api_key="sk-...")
        vulns = client.vulnerabilities.list(limit=10)
        actor = client.threat_actors.get("apt28-uuid")
    """

    def __init__(
        self,
        api_key: str | None = None,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        *,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self._http = SyncHttpClient(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            transport=transport,
        )

        # Entities
        self.vulnerabilities = Vulnerabilities(self._http)
        self.threat_actors = ThreatActors(self._http)
        self.malware = Malware(self._http)
        self.detections = Detections(self._http)
        self.malware_samples = MalwareSamples(self._http)
        self.malware_sample_analyses = MalwareSampleAnalyses(self._http)
        self.malware_sample_reports = MalwareSampleReports(self._http)
        self.exploits = Exploits(self._http)
        self.exploitations = Exploitations(self._http)
        self.organizations = Organizations(self._http)
        self.products = Products(self._http)
        self.attack_patterns = AttackPatterns(self._http)
        self.breaches = Breaches(self._http)
        self.advisories = TechnologyProductAdvisories(self._http)
        self.weaknesses = Weaknesses(self._http)
        self.defense_patterns = DefensePatterns(self._http)
        self.distro_packages = DistroPackages(self._http)

        # Content
        self.stories = Stories(self._http)
        self.references = References(self._http)
        self.sources = Sources(self._http)
        self.content_chunks = ContentChunks(self._http)
        self.ingest_files = IngestFiles(self._http)

        # Observables & Opinions
        self.observables = Observables(self._http)
        self.opinions = Opinions(self._http)

        # Analytics
        self.mentions = Mentions(self._http)
        self.search = Search(self._http)
        self.saved_searches = SavedSearches(self._http)
        self.selection = Selection(self._http)

        # Platform
        self.industries = Industries(self._http)
        self.schedules = Schedules(self._http)
        self.workspaces = Workspaces(self._http)
        self.exports = Exports(self._http)
        self.integrations = Integrations(self._http)
        self.vulnerable_configurations = VulnerableConfigurations(self._http)
        self.vtpcs = Vtpcs(self._http)
        self.assets = Assets(self._http)
        self.packages = Packages(self._http)
        self.extensions = Extensions(self._http)
        self.geographies = Geographies(self._http)
        self.tenants = Tenants(self._http)
        self.findings = Findings(self._http)
        self.finding_definitions = FindingDefinitions(self._http)
        self.profiles = Profiles(self._http)
        self.sightings = Sightings(self._http)
        self.issues = Issues(self._http)

        # Account
        self.user = User(self._http)

    def health(self) -> dict[str, Any]:
        """Check API health (unauthenticated).

        Returns ``{"message": "OK", "status": "HEALTHY"}`` when the
        API is reachable and operational.
        """
        return self._http.get("/health")

    def whoami(self) -> dict[str, Any]:
        """Return the current authenticated user's information.

        Shortcut for ``client.user.me()``.  Verifies that the
        configured API key is valid and returns user details
        (uuid, email, first_name, last_name).
        """
        return self.user.me()

    def close(self) -> None:
        """Close the underlying HTTP connection."""
        self._http.close()

    def __enter__(self) -> MalloryApi:
        return self

    def __exit__(self, *args) -> None:
        self.close()


class AsyncMalloryApi:
    """Asynchronous client for the Mallory threat intelligence API.

    Usage::

        from malloryapi import AsyncMalloryApi

        async with AsyncMalloryApi(api_key="sk-...") as client:
            vulns = await client.vulnerabilities.list(limit=10)
            actor = await client.threat_actors.get("apt28-uuid")
    """

    def __init__(
        self,
        api_key: str | None = None,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        *,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        self._http = AsyncHttpClient(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            transport=transport,
        )

        # Entities
        self.vulnerabilities = AsyncVulnerabilities(self._http)
        self.threat_actors = AsyncThreatActors(self._http)
        self.malware = AsyncMalware(self._http)
        self.detections = AsyncDetections(self._http)
        self.malware_samples = AsyncMalwareSamples(self._http)
        self.malware_sample_analyses = AsyncMalwareSampleAnalyses(self._http)
        self.malware_sample_reports = AsyncMalwareSampleReports(self._http)
        self.exploits = AsyncExploits(self._http)
        self.exploitations = AsyncExploitations(self._http)
        self.organizations = AsyncOrganizations(self._http)
        self.products = AsyncProducts(self._http)
        self.attack_patterns = AsyncAttackPatterns(self._http)
        self.breaches = AsyncBreaches(self._http)
        self.advisories = AsyncTechnologyProductAdvisories(self._http)
        self.weaknesses = AsyncWeaknesses(self._http)
        self.defense_patterns = AsyncDefensePatterns(self._http)
        self.distro_packages = AsyncDistroPackages(self._http)

        # Content
        self.stories = AsyncStories(self._http)
        self.references = AsyncReferences(self._http)
        self.sources = AsyncSources(self._http)
        self.content_chunks = AsyncContentChunks(self._http)
        self.ingest_files = AsyncIngestFiles(self._http)

        # Observables & Opinions
        self.observables = AsyncObservables(self._http)
        self.opinions = AsyncOpinions(self._http)

        # Analytics
        self.mentions = AsyncMentions(self._http)
        self.search = AsyncSearch(self._http)
        self.saved_searches = AsyncSavedSearches(self._http)
        self.selection = AsyncSelection(self._http)

        # Platform
        self.industries = AsyncIndustries(self._http)
        self.schedules = AsyncSchedules(self._http)
        self.workspaces = AsyncWorkspaces(self._http)
        self.exports = AsyncExports(self._http)
        self.integrations = AsyncIntegrations(self._http)
        self.vulnerable_configurations = AsyncVulnerableConfigurations(self._http)
        self.vtpcs = AsyncVtpcs(self._http)
        self.assets = AsyncAssets(self._http)
        self.packages = AsyncPackages(self._http)
        self.extensions = AsyncExtensions(self._http)
        self.geographies = AsyncGeographies(self._http)
        self.tenants = AsyncTenants(self._http)
        self.findings = AsyncFindings(self._http)
        self.finding_definitions = AsyncFindingDefinitions(self._http)
        self.profiles = AsyncProfiles(self._http)
        self.sightings = AsyncSightings(self._http)
        self.issues = AsyncIssues(self._http)

        # Account
        self.user = AsyncUser(self._http)

    async def health(self) -> dict[str, Any]:
        """Check API health (unauthenticated).

        Returns ``{"message": "OK", "status": "HEALTHY"}`` when the
        API is reachable and operational.
        """
        return await self._http.get("/health")

    async def whoami(self) -> dict[str, Any]:
        """Return the current authenticated user's information.

        Shortcut for ``client.user.me()``.  Verifies that the
        configured API key is valid and returns user details
        (uuid, email, first_name, last_name).
        """
        return await self.user.me()

    async def aclose(self) -> None:
        """Close the underlying HTTP connection."""
        await self._http.aclose()

    async def __aenter__(self) -> AsyncMalloryApi:
        return self

    async def __aexit__(self, *args) -> None:
        await self.aclose()

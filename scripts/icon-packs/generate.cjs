'use strict';

const { readFile, readdir, writeFile } = require('node:fs/promises');
const { execFileSync } = require('node:child_process');

const safeSegment = /^(?!\.{1,2}$)[\w.-]+$/;
const isPath = value => typeof value === 'string' && value.length <= 240 &&
    value.split('/').every(segment => safeSegment.test(segment));
const escapePath = value => value.split('/').map(encodeURIComponent).join('/');

async function getJson(url, limit) {
    if (process.argv.includes('--gh')) {
        const endpoint = new URL(url);
        return JSON.parse(execFileSync('gh', ['api', endpoint.pathname + endpoint.search],
            { encoding: 'utf8', maxBuffer: limit }));
    }
    const headers = { 'User-Agent': 'FoliCon-IconPack-Catalog' };
    if (process.env.GITHUB_TOKEN) {
        headers.Authorization = 'Bearer ' + process.env.GITHUB_TOKEN;
    }
    const response = await fetch(url, {
        redirect: 'error',
        headers,
        signal: AbortSignal.timeout(30_000)
    });
    if (!response.ok || !response.body) {
        throw new Error(url + ' returned HTTP ' + response.status);
    }
    const chunks = [];
    let count = 0;
    for await (const chunk of response.body) {
        count += chunk.length;
        if (count > limit) {
            throw new Error('GitHub listing is too large.');
        }
        chunks.push(chunk);
    }
    return JSON.parse(Buffer.concat(chunks, count).toString('utf8'));
}

async function validateSource(pack) {
    const { source } = pack;
    const base = 'https://api.github.com/repos/' + source.repository;
    const ref = await getJson(base + '/git/ref/heads/' + escapePath(source.branch), 32 * 1024);
    const sha = ref?.object?.sha;
    if (!/^[a-f0-9]{40}$/.test(sha)) {
        throw new Error('Could not resolve the branch revision for ' + pack.id);
    }

    const listing = await getJson(base + '/git/trees/' + sha + '?recursive=1', 4 * 1024 * 1024);
    if (listing.truncated || !Array.isArray(listing.tree)) {
        throw new Error('Invalid source listing for ' + pack.id);
    }
    const files = listing.tree.filter(entry => entry.type === 'blob' && entry.mode === '100644');
    const prefix = source.directory + '/';
    const icons = files.filter(entry => entry.path.startsWith(prefix) &&
        /^[\w.-]+\.svg$/i.test(entry.path.slice(prefix.length)) && entry.size > 0 && entry.size <= 4 * 1024 * 1024)
        .map(entry => {
            let stem = entry.path.slice(prefix.length, -4);
            if (source.filenamePrefix && stem.startsWith(source.filenamePrefix)) {
                stem = stem.slice(source.filenamePrefix.length);
            }
            return {
                id: stem.toLowerCase().replaceAll('_', '-'),
                name: stem.replace(/([a-z0-9])([A-Z])/g, '$1 $2').replace(/[-_]/g, ' ')
                    .replace(/\b[a-z]/g, letter => letter.toUpperCase()),
                path: entry.path
            };
        })
        .filter(icon => /^[a-z0-9][a-z0-9-]{0,63}$/.test(icon.id) &&
            !/^(?:tmdb|igdb|deviantart|professional|con|prn|aux|nul|com[1-9]|lpt[1-9])$/.test(icon.id))
        .sort((left, right) => left.name.localeCompare(right.name, 'en'));
    if (!icons.length || icons.length > 500 || new Set(icons.map(icon => icon.id)).size !== icons.length ||
        !files.some(file => file.path === source.licenseFile) || !files.some(file => file.path === source.creditsFile)) {
        throw new Error('Missing license, credits, or supported SVGs for ' + pack.id);
    }
    console.log('Validated ' + icons.length + ' upstream SVGs for ' + pack.id);
    return { pack, revision: sha, icons };
}

async function main() {
    const directory = 'icon-packs/definitions';
    const filenames = (await readdir(directory)).filter(file => file.endsWith('.json')).sort();
    if (filenames.length > 200) {
        throw new Error('The icon pack catalog contains too many entries.');
    }

    const iconPacks = [];
    const index = [];
    for (const filename of filenames) {
        const pack = JSON.parse(await readFile(directory + '/' + filename, 'utf8'));
        const { id, name, description, author, license, source } = pack;
        if (!/^[a-z0-9][a-z0-9-]{0,63}$/.test(id) || filename !== id + '.json' ||
            ![name, description, author, license].every(value => typeof value === 'string' && value.trim() && value.length <= 500) ||
            !isPath(source?.repository) || source.repository.split('/').length !== 2 ||
            ![source.branch, source.directory, source.licenseFile, source.creditsFile].every(isPath) ||
            (source.filenamePrefix != null && !safeSegment.test(source.filenamePrefix))) {
            throw new Error('Invalid icon pack definition: ' + filename);
        }
        index.push(await validateSource(pack));
        iconPacks.push(pack);
    }
    await writeFile('icon-packs/catalog.json', JSON.stringify({ schemaVersion: 1, iconPacks, index }, null, 2) + '\n');
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
